#!/usr/bin/env bash
set -euo pipefail

BASE_URL="${BASE_URL:-http://localhost:8000}"
for path in / /health /ready /version /api/incidents; do
  echo "GET $path"
  curl --fail --silent --show-error --max-time 5 "$BASE_URL$path"
  echo
done
metrics=$(curl --fail --silent --max-time 5 "$BASE_URL/metrics")
grep -q '^cloudforge_health_status 1' <<<"$metrics"
echo "Smoke test passed."
