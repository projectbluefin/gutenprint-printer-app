#!/usr/bin/env bash
set -euo pipefail

# Host-only test for independent retries during installation and generation.
root="$(cd "$(dirname "$0")/.." && pwd)"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT

mkdir -p "$tmp/project/scripts" "$tmp/bin" "$tmp/home"
cp "$root/Justfile" "$tmp/project/Justfile"
cat > "$tmp/project/scripts/stage-fsdk-version.sh" <<'EOF'
#!/bin/sh
exit 0
EOF
chmod +x "$tmp/project/scripts/stage-fsdk-version.sh"

export LOG="$tmp/log"
export PIP_COUNT="$tmp/pip_count"
export SBOM_COUNT="$tmp/sbom_count"
export SLEEPS="$tmp/sleeps"
export TEST_SHA="0123456789abcdef0123456789abcdef01234567"

cat > "$tmp/bin/git" <<'EOF'
#!/bin/sh
if [ "${1:-}" = "rev-parse" ] && [ "${2:-}" = "HEAD" ]; then
  printf '%s\n' "$TEST_SHA"
  exit 0
fi
echo "unexpected git call: $*" >&2
exit 99
EOF

cat > "$tmp/bin/podman" <<'EOF'
#!/usr/bin/env bash
set -euo pipefail
[[ "${1:-}" == "run" ]] || { echo "unexpected podman subcommand: ${1:-}" >&2; exit 99; }
shift
while [[ $# -gt 0 ]]; do
  case "$1" in
    -e) export "${2?}"; shift 2 ;;
    --device|-v|-w) shift 2 ;;
    --rm|--privileged|--network=*) shift ;;
    *) break ;;
  esac
done
# Drop the container image argument and execute the container command directly.
shift
exec "$@"
EOF

cat > "$tmp/bin/pip" <<'EOF'
#!/usr/bin/env bash
set -euo pipefail
printf 'pip %s\n' "$*" >> "$LOG"
count=$(( $(< "$PIP_COUNT") + 1 ))
echo "$count" > "$PIP_COUNT"
if [[ "$count" -le "${FAIL_PIP:-0}" ]]; then
  echo 'ERROR: failed to clone buildstream-sbom' >&2
  exit 1
fi
exit 0
EOF

cat > "$tmp/bin/buildstream-sbom" <<'EOF'
#!/usr/bin/env bash
set -euo pipefail
printf 'buildstream-sbom %s\n' "$*" >> "$LOG"
count=$(( $(< "$SBOM_COUNT") + 1 ))
echo "$count" > "$SBOM_COUNT"
if [[ "$count" -le "${FAIL_SBOM:-0}" ]]; then
  echo 'ERROR: failed to download build definitions' >&2
  exit 1
fi
exit 0
EOF

cat > "$tmp/bin/sleep" <<'EOF'
#!/bin/sh
printf '%s\n' "$1" >> "$SLEEPS"
EOF

chmod +x "$tmp/bin/"*

run_sbom() {
  echo 0 > "$PIP_COUNT"
  echo 0 > "$SBOM_COUNT"
  : > "$LOG"
  : > "$SLEEPS"
  rc=0
  (
    cd "$tmp/project"
    HOME="$tmp/home" PATH="$tmp/bin:$PATH" FAIL_PIP="$1" FAIL_SBOM="${2:-0}" just sbom \
      > "$tmp/out" 2> "$tmp/err"
  ) || rc=$?
  pip_calls="$(< "$PIP_COUNT")"
  sbom_calls="$(< "$SBOM_COUNT")"
  sleeps="$(paste -sd' ' "$SLEEPS")"
}

expect() {
  local label="$1" exp_rc="$2" exp_pip="$3" exp_sbom="$4" exp_sleeps="$5"
  if [[ "$rc" -ne "$exp_rc" || "$pip_calls" -ne "$exp_pip" || "$sbom_calls" -ne "$exp_sbom" || "$sleeps" != "$exp_sleeps" ]]; then
    cat "$tmp/err" >&2
    printf 'sbom test (%s): exit %d, pip %d, sbom %d, sleeps "%s"; expected exit %d, pip %d, sbom %d, sleeps "%s"\n' \
      "$label" "$rc" "$pip_calls" "$sbom_calls" "$sleeps" \
      "$exp_rc" "$exp_pip" "$exp_sbom" "$exp_sleeps" >&2
    exit 1
  fi
}

# 1. Succeeds on the first attempt with the pinned VCS requirement and flags.
run_sbom 0
expect 'no outage' 0 1 1 ''
grep -qxF \
  'pip install --quiet --no-build-isolation --no-deps git+https://gitlab.com/BuildStream/buildstream-sbom.git@0706fec3bedf6f73bd9d2fed32c2aed585feef8d' \
  "$LOG"
grep -F -- "--spdx-namespace https://github.com/projectbluefin/gutenprint-printer-app/sbom/${TEST_SHA}" "$LOG" >/dev/null

# 2. Fails once then succeeds on the second attempt.
run_sbom 1
expect 'single transient failure' 0 2 1 '5'

# 3. Fails twice then succeeds on the third attempt.
run_sbom 2
expect 'two transient failures' 0 3 1 '5 5'

# 4. Keeps failing: fails the job after 3 attempts and never runs buildstream-sbom.
run_sbom 99
expect 'persistent failure' 1 3 0 '5 5'
grep -q 'buildstream-sbom installation failed after 3 attempts' "$tmp/err"

run_sbom 0 1
expect 'one failed generation' 0 1 2 '30'

run_sbom 0 2
expect 'two failed generations' 0 1 3 '30 60'

run_sbom 0 99
expect 'persistent generation failure' 1 1 3 '30 60'
grep -q 'SBOM generation failed (attempt 3/3)' "$tmp/err"

echo 'sbom retry OK'
