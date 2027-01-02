"""Every cosign install step must name the cosign version it installs.

Without `cosign-release`, sigstore/cosign-installer installs its own default,
which can be older than the newest cosign release and keep known flaws.
"""

from __future__ import annotations

import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
VERSION = "v3.1.7"


def install_steps():
    """Yield (file, step) for cosign installs in workflows and local actions."""
    github = ROOT / ".github"
    for path in sorted([*github.glob("workflows/*.y*ml"),
                        *github.glob("actions/**/action.y*ml")]):
        document = yaml.load(path.read_text(), Loader=yaml.BaseLoader)
        jobs = [*document.get("jobs", {}).values(), document.get("runs", {})]
        for job in jobs:
            for step in job.get("steps", []):
                if step.get("uses", "").startswith("sigstore/cosign-installer@"):
                    yield path.relative_to(ROOT), step


class CosignVersionTests(unittest.TestCase):
    def test_every_install_step_names_the_version(self):
        steps = list(install_steps())
        self.assertTrue(steps, "no cosign install step found")
        for path, step in steps:
            with self.subTest(file=str(path), step=step.get("name")):
                self.assertEqual(step.get("with", {}).get("cosign-release"), VERSION)


if __name__ == "__main__":
    unittest.main()
