# INC-004: Network Access Failure

**Status:** Resolved  
**Severity:** Low (controlled training exercise)  
**Environment:** AWS EC2, CloudForge

## Incident Summary

The CloudForge application became inaccessible over HTTP from my Mac after the EC2 security group's allowed HTTP CIDR was changed to an incorrect IP address.

## Impact

External access to the application was temporarily blocked. The application itself continued running on the EC2 instance.

## Investigation

- Used `curl` to test the application health endpoint.
- Confirmed the request timed out instead of returning an HTTP response.
- Inspected the EC2 instance's security group using AWS CLI.
- Identified that the inbound HTTP rule allowed traffic only from an incorrect IP address.
- Confirmed the application container was still running and healthy on EC2.

## Root Cause

The security group's inbound HTTP rule allowed traffic from the wrong public IP address. Requests from my Mac did not match the rule and were silently dropped.

## Resolution

- Restored the correct public IP CIDR in `terraform.tfvars`.
- Ran `terraform plan` to review the proposed change.
- Applied the corrected security group rule using `terraform apply`.

## Verification

Ran:

```bash
curl -i --connect-timeout 5 --max-time 10 http://3.27.144.52/health
```

Result:

- HTTP 200 OK
- Application returned `{"status": "healthy"}`.
- External access was restored.

## Lessons Learned

- Security groups control which inbound traffic can reach an instance.
- A blocked connection can time out without returning an HTTP error.
- An application can remain healthy internally while being inaccessible externally.
- Terraform provides a controlled way to update and restore infrastructure configuration.

## Prevention

- Verify allowed CIDR ranges before applying network changes.
- Review Terraform plans before applying.
- Test external connectivity after modifying security group rules.