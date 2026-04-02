#!/usr/bin/env bash
set -euo pipefail

python3 -m py_compile src/main.py tests/test_smoke.py
