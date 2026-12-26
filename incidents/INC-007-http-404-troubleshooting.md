# INC-007: HTTP 404 Troubleshooting

**Status:** Resolved  
**Severity:** Low (local training environment)  
**Impact:** Requests to an undefined application route returned HTTP 404. No application outage occurred.

## Customer report

"The application returns a 404 error when requesting a page."

## Investigation

1. Requested `/not-found` using `curl`.
2. Confirmed the application returned HTTP 404 Not Found.
3. Inspected Docker application logs using `grep`.
4. Found a log entry showing the `/not-found` request with status `404`.

## Root Cause

The requested `/not-found` route does not exist in the application. The server correctly returned HTTP 404.

## Recovery

No recovery was required. The application behaved as expected.

## Verification

- Confirmed the HTTP 404 response using `curl`.
- Confirmed the matching request and status in Docker logs.
- Existing application health endpoint remained available.

## Lessons Learned

- HTTP 404 means the requested resource or route was not found.
- An HTTP 404 does not necessarily indicate an application outage.
- `curl` helps inspect HTTP responses.
- Docker logs help identify which requests reached the application and how they were handled.