#!/usr/bin/env bash
# bootstrap-venv.sh — create the gate venv with exactly the dependencies the
# offline registry gates import (jsonschema + regex + pyyaml: the generators
# read vendored YAML-ish sources and the validators pin the NIST schemas).
# Idempotent: an existing venv with the right deps is left alone.
#
# Usage:
#   ./scripts/bootstrap-venv.sh            # creates ./venv (human use)
#   VENV=.venv-ci ./scripts/bootstrap-venv.sh   # custom location (CI)
#
# The CI workflow creates its own venv every run (a gitignored local .venv
# does not exist on a fresh runner) — keep the dep list here and in
# .github/workflows/registry-ci.yml in step.
set -euo pipefail

cd "$(dirname "$0")/.."
VENV_DIR="${VENV:-venv}"
PYTHON="${PYTHON:-python3}"

if [ ! -x "$VENV_DIR/bin/python" ]; then
    echo "creating $VENV_DIR"
    "$PYTHON" -m venv "$VENV_DIR"
fi

"$VENV_DIR/bin/pip" install --quiet --disable-pip-version-check jsonschema regex pyyaml
echo "gate venv ready: $VENV_DIR ($("$VENV_DIR/bin/python" --version))"