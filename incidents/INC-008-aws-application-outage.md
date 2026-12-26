# INC-008: AWS Application Outage Incident Report

## Incident Summary
CloudForge application container stopped running on AWS EC2.

## Environment
- Platform: AWS EC2
- Region: ap-southeast-2 (Sydney)
- Application: CloudForge
- Container: cloudforgeapp

## Impact
The application became temporarily unavailable during a controlled troubleshooting exercise.

## Investigation
- Checked EC2 instance health.
- Used AWS Systems Manager (SSM) to access the server remotely.
- Used Docker commands to inspect container status.
- Confirmed the application container was stopped.

## Root Cause
The container was deliberately stopped as part of a controlled incident simulation.

## Resolution
Restarted the application container using:

`docker start cloudforgeapp`

## Verification
- Docker confirmed the container restarted.
- Application health endpoint returned HTTP 200.
- Response: `{"status":"healthy"}`

## Lessons Learned
- Check container status before taking action.
- Use application logs and monitoring to investigate failures.
- Use AWS Systems Manager for remote server operations.
- Verify application recovery after restarting a service.

## Final Status
Resolved. Application healthy.
