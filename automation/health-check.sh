#!/usr/bin/env bash
set -euo pipefail

URL="${1:-http://localhost:8000/health}"
if curl --fail --silent --show-error --max-time 5 "$URL"; then
  echo
  echo "HEALTH CHECK: PASS"
else
  echo "HEALTH CHECK: FAIL ($URL)" >&2
  exit 1
fi
