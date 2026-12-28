"""A print job that never reaches the socket sink must fail, not hang.

tests/socket-sink.py waits for a connection without a time limit. The image
tests that capture a job with it must therefore notice the missing output
before they wait for the sink, or the CI job sits idle until its own limit.

The real print_with_sink function is sliced out of each script and run with
stand-ins for the image, so this needs no image and no network.
"""
import re
import subprocess
import tempfile
import unittest
from pathlib import Path

TESTS = Path(__file__).resolve().parent

# The python3 stand-in replaces the sink with a process that outlives the
# time limit below, as a sink without a connection does.
HARNESS = """
set -euo pipefail
NAME=test PORT=1 SINK_PORT=2 PRINTER=test PRINTER_URI=test COOKIE_JAR=/dev/null SINK_PID=""
trap '[[ -z "$SINK_PID" ]] || kill "$SINK_PID"' EXIT
fail() { echo "FAIL: $*" >&2; exit 1; }
sleep() { :; }
python3() { exec sleep 20 >/dev/null 2>&1; }
podman() { :; }
curl() { :; }
extract_session_token() { echo token; }
wait_for_idle_queue() { :; }
wait_for_sink() { :; }
dump_diagnostics() { :; }
"""


class PrintWithSinkTests(unittest.TestCase):
    def assert_fails_without_output(self, script, *args):
        source = (TESTS / script).read_text(encoding="utf-8")
        function = re.search(r"^print_with_sink\(\) \{\n.*?^\}\n", source, re.M | re.S)
        self.assertIsNotNone(function, "print_with_sink not found in " + script)
        with tempfile.NamedTemporaryFile() as output:
            result = subprocess.run(
                ["bash", "-c", HARNESS + function.group(0) + 'print_with_sink "$@"\n',
                 "bash", *args, output.name],
                capture_output=True, text=True, timeout=10)
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("no socket output captured", result.stderr)

    def test_vendor_options_payload(self):
        self.assert_fails_without_output("vendor-options-payload.sh", "")

    def test_device_settings_web_admin(self):
        self.assert_fails_without_output("device-settings-web-admin.sh")


if __name__ == "__main__":
    unittest.main()
