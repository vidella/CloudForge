\# INC-001: Application Health Check Failure

**Status:** Resolved  
**Severity:** Low (local training environment)  
**Environment:** Docker Compose, CloudForge

## Summary

A controlled local failure simulation was performed to test the application's health-check behaviour. The application was deliberately placed into an unhealthy state, monitored, and successfully recovered.

## Impact

While the simulation was active, the `/health` endpoint returned HTTP 503, indicating that the application was unhealthy.

No cloud resources were involved. The exercise was conducted entirely in a local Docker Compose environment.

## Root Cause

Deliberate. The `/simulate/failure` endpoint changes the application's health state to unhealthy. This simulation is enabled only when `ENABLE_SIMULATION=true`.

## How It Shows Up

- `/health` returns HTTP 503 with `{"status": "unhealthy"}`.
- `/metrics` is configured to report `cloudforge_health_status 0` when unhealthy.
- Application logs record repeated HTTP 503 responses from `/health`.
- Docker's configured health check can mark the container unhealthy after repeated failures.

## Investigation

The following checks were performed:

- Used `docker compose ps` to inspect container status.
- Used `docker compose logs app --tail=50` to inspect application logs.
- Used `curl -i` to test the health and simulation endpoints.
- Confirmed that the application returned HTTP 503 during the simulated failure.

## Recovery

Called the recovery endpoint:

`/simulate/recovery`

This restored the application's health state.

## Verification

The recovery was confirmed through the following results:

| Test | Expected result | Result |
|---|---|---|
| Initial `/health` | HTTP 200 | Passed |
| `/simulate/failure` | Failure activated | Passed |
| Failed `/health` | HTTP 503 | Passed |
| Application logs | HTTP 503 requests recorded | Passed |
| `/simulate/recovery` | Application restored | Passed |
| Final `/health` | HTTP 200 | Passed |

Final response:

`{"status": "healthy"}`

**Note:** Docker's unhealthy container state and Grafana dashboard visualisation were not independently verified during this rerun.

## Lesson Learned

A running application is not necessarily a healthy application. Health endpoints, container health checks, application logs, and monitoring metrics provide different ways to detect and investigate application failures.

## Evidence

Terminal output from the original run was not attached. A subsequent rerun reproduced the failure and recovery successfully. Screenshots of the terminal output can be added as supporting evidence.