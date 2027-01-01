"""Publishing must never move `stable` back to an older commit.

Re-running an old, failed publish run keeps that run's commit, so without a
check it would move `<VERSION>` and `stable` backwards. This runs the real
"Tag the verified image" script from the publish workflow in a throwaway git
history, with stand-ins for skopeo and oras, so no registry is needed.
"""

from __future__ import annotations

import hashlib
import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = ROOT / ".github/workflows/registry-actions.yml"

# A tag set by this run reads back as the newly published index.
SKOPEO = """#!/usr/bin/env bash
ref="${!#}"
if [[ -f tagged ]] && grep -Fxq "${ref##*:}" tagged; then cat new.json; exit 0; fi
if [[ -f stable.json ]]; then cat stable.json; exit 0; fi
cat stable.err >&2
exit 1
"""
# Sets tags in the order given; `fail-stable` stops it at `stable`.
ORAS = """#!/usr/bin/env bash
for tag in "${@:3}"; do
  if [[ -f fail-stable && "$tag" == stable ]]; then exit 1; fi
  printf '%s\\n' "$tag" >> tagged
done
"""


def publish_steps():
    workflow = yaml.load(WORKFLOW.read_text(), Loader=yaml.BaseLoader)
    return workflow["jobs"]["publish"]["steps"]


class StableGuardTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        for name, body in (("skopeo", SKOPEO), ("oras", ORAS)):
            stub = self.dir / name
            stub.write_text(body)
            stub.chmod(0o755)
        self.git("init", "-q")
        self.older = self.commit("older")
        self.newer = self.commit("newer")

    def git(self, *args):
        return subprocess.run(
            ["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid",
             "-c", "commit.gpgsign=false", *args],
            cwd=self.dir, check=True, capture_output=True, text=True,
        ).stdout.strip()

    def commit(self, message):
        self.git("commit", "-q", "--allow-empty", "-m", message)
        return self.git("rev-parse", "HEAD")

    def stable_is(self, revision):
        annotations = {"org.opencontainers.image.revision": revision}
        (self.dir / "stable.json").write_text(json.dumps({"annotations": annotations}))

    def publish(self, revision):
        script = next(
            s["run"] for s in publish_steps()
            if s.get("name") == "Tag the verified image"
        )
        new = b'{"new": true}'
        (self.dir / "new.json").write_bytes(new)
        env = dict(
            os.environ,
            PATH=f"{self.dir}{os.pathsep}{os.environ['PATH']}",
            IMAGE="registry.invalid/app",
            DIGEST="sha256:" + hashlib.sha256(new).hexdigest(),
            X86_64_DIGEST="sha256:x86",
            AARCH64_DIGEST="sha256:arm",
            VERSION="1.0.0-1",
            REVISION=revision,
        )
        return subprocess.run(
            ["bash", "-c", script], cwd=self.dir, env=env,
            capture_output=True, text=True,
        )

    def tagged(self):
        log = self.dir / "tagged"
        return log.read_text().split() if log.exists() else []

    def assert_published(self, result):
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("stable", self.tagged())

    def assert_refused(self, result, message):
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(message, result.stderr)
        self.assertEqual(self.tagged(), [])

    def test_newer_commit_moves_stable(self):
        self.stable_is(self.older)
        self.assert_published(self.publish(self.newer))

    def test_interrupted_tagging_can_be_rerun(self):
        # The publish job refuses a commit whose sha- tag exists.
        self.stable_is(self.older)
        failure = self.dir / "fail-stable"
        failure.touch()
        self.assertNotEqual(self.publish(self.newer).returncode, 0)
        self.assertNotIn(f"sha-{self.newer}", self.tagged())
        failure.unlink()
        self.assert_published(self.publish(self.newer))
        self.assertEqual(self.tagged()[-1], f"sha-{self.newer}")

    def test_older_commit_is_refused(self):
        self.stable_is(self.newer)
        self.assert_refused(self.publish(self.older), "Refusing to move tags backwards")

    def test_unknown_stable_commit_is_refused(self):
        self.stable_is("0" * 40)
        self.assert_refused(self.publish(self.newer), "Refusing to move tags backwards")

    def test_stable_without_revision_is_refused(self):
        (self.dir / "stable.json").write_text("{}")
        self.assert_refused(self.publish(self.newer), "Cannot read the revision")

    def test_first_publication_is_allowed(self):
        for error in ("manifest unknown", "name unknown"):
            with self.subTest(error=error):
                (self.dir / "tagged").unlink(missing_ok=True)
                (self.dir / "stable.err").write_text(error)
                self.assert_published(self.publish(self.newer))

    def test_registry_error_is_refused(self):
        (self.dir / "stable.err").write_text("503 Service Unavailable")
        self.assert_refused(self.publish(self.newer), "Could not read")

    def test_publish_checks_out_full_history(self):
        checkout = next(
            s for s in publish_steps()
            if s.get("uses", "").startswith("actions/checkout@")
        )
        self.assertEqual(checkout["with"].get("fetch-depth"), "0")


if __name__ == "__main__":
    unittest.main()
