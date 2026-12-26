# INC-002: Bad Deployment and Rollback

**Status:** Resolved  
**Severity:** Low (controlled training exercise)  
**Environment:** AWS EC2, CloudForge

## Summary
A deliberately faulty application image was deployed to test the deployment script's health-check and rollback behaviour.

## Impact
The new application version failed its health check. The deployment was rejected and the previous working image was restored.

## Investigation and Evidence
- New image: `cloudforge:6ce2795-amd64`
- Deployment script reported: `New version failed its health check`
- Rollback script reported: `Rolling back to 94fe85bd6167aabe826be499447a72ff776cee34`
- Verified the restored container was running.
- Verified the public `/health` endpoint returned HTTP 200 with `{"status":"healthy"}`.

## Root Cause
The test image contained a deliberately modified health-check condition that caused the application health endpoint to fail.

## Recovery
The deployment script restored the previous working image:
`94fe85bd6167aabe826be499447a72ff776cee34`

## Prevention
- Run health checks before accepting a deployment.
- Keep the previous working image available for rollback.
- Verify application health after rollback.
