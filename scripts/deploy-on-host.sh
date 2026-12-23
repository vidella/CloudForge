#!/usr/bin/env bash
# Runs on the EC2 host. Replaces the app container and rolls back if unhealthy.
set -euo pipefail

IMAGE="$1"
REGION="$2"
LOG_GROUP="$3"
NAME=cloudforgeapp

aws ecr get-login-password --region "$REGION" |
  docker login --username AWS --password-stdin "${IMAGE%%/*}"
docker pull "$IMAGE"

previous=$(docker inspect --format '{{.Config.Image}}' "$NAME" 2>/dev/null || true)

start() {
  docker rm -f "$NAME" >/dev/null 2>&1 || true
  docker run -d --name "$NAME" --restart unless-stopped \
    -p 80:8000 \
    --read-only --cap-drop ALL --security-opt no-new-privileges \
    --log-driver awslogs \
    --log-opt awslogs-region="$REGION" \
    --log-opt awslogs-group="$LOG_GROUP" \
    "$1"
}

healthy() {
  for _ in $(seq 1 15); do
    curl --fail --silent --max-time 2 http://localhost/health >/dev/null && return 0
    sleep 2
  done
  return 1
}

if start "$IMAGE" && healthy; then
  echo "Deployed $IMAGE"
  docker image prune -af >/dev/null
  exit 0
fi

echo "New version failed its health check" >&2
if [ -n "$previous" ]; then
  echo "Rolling back to $previous" >&2
  start "$previous"
fi
exit 1
