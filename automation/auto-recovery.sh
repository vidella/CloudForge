#!/usr/bin/env bash
set -euo pipefail

CONTAINER="cloudforgeapp"

health=$(docker inspect --format='{{.State.Health.Status}}' "$CONTAINER")

if [ "$health" = "healthy" ]; then
  echo "APPLICATION HEALTHY: No action needed."
  exit 0
fi

echo "APPLICATION UNHEALTHY: Restarting $CONTAINER..."

docker restart "$CONTAINER"

echo "Waiting for application health..."

for attempt in {1..15}; do
  health=$(docker inspect --format='{{.State.Health.Status}}' "$CONTAINER")

  if [ "$health" = "healthy" ]; then
    echo "RECOVERY SUCCESSFUL"
    exit 0
  fi

  echo "Health check attempt $attempt/15..."
  sleep 2
done

echo "RECOVERY FAILED: Container did not become healthy." >&2
exit 1
