# INC-001: Application health check failure

**Status:** Resolved  
**Severity:** Low (local training environment)  
**Environment:** Docker Compose, CloudForge

## Summary
A controlled local exercise, completed: the application's failure simulation was used to make the health check fail, then the application was recovered.

## Impact
`/health` returns HTTP 503 while the simulation is active. No cloud resources are involved.

## Root Cause
Deliberate. `/simulate/failure` sets the application's health state to unhealthy (enabled only when `ENABLE_SIMULATION=true`).

## How it shows up
- `/health` returns HTTP 503 with `{"status": "unhealthy"}`.
- `/metrics` reports `cloudforge_health_status 0`.
- Docker's health check (every 10 s, 3 retries) marks the container unhealthy.

## Recovery
Call `/simulate/recovery`.

## Verification
`/health` returns HTTP 200 with `{"status": "healthy"}`.

## Lesson
A running application can still be unhealthy, so check the health endpoint and not only whether the process is up.

*Terminal output from the original run is not attached.*
