# INC-001: Application health check failure

**Status:** Exercise not yet completed  
**Severity:** Low (local training environment)  
**Impact:** The application health endpoint returns HTTP 503 and Docker may mark the container unhealthy.

## Customer report

"The application is responding, but our health check says it is unhealthy."

## Your investigation

1. Check `/health` and record the HTTP status.
2. Check `docker compose ps` and the container health status.
3. Inspect application logs.
4. Open `/metrics` and find `cloudforge_health_status`.
5. Identify how the lab's failure simulation changes health state.

## Recovery

Call `http://localhost:8000/simulate/recovery` and verify `/health` returns HTTP 200 again.

## Your write-up

Fill in: symptom, evidence, root cause, exact recovery action, verification and prevention. Do not copy a generic answer; record what you observed.
