#!/usr/bin/env bash

set -euo pipefail

here="$(realpath "$(dirname "$0")")"

cd "$here/.."

export PYTHONBREAKPOINT=python_http_pdb.probe.set_trace

uv run test/guest.py
