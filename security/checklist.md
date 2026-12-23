# Security decisions

## In place
- No stored AWS keys: GitHub Actions uses OIDC, limited to one repository and the `production` environment.
- No SSH: administration and deploys use Systems Manager.
- Inbound traffic is port 80 from one CIDR only; outbound is HTTPS only.
- IMDSv2 required; hop limit 1 keeps instance credentials away from containers.
- Encrypted root volume; immutable, scanned image tags.
- Non-root container, read-only filesystem and dropped capabilities (EC2 and Kubernetes).
- Third-party GitHub Actions pinned to commit SHAs.
- Failure-simulation endpoints are off unless explicitly enabled.

## Known gaps
- HTTP only. No TLS, so the API token must never be sent to the public address over an untrusted network.
- The deployed app has no `API_TOKEN`, so writes are disabled in AWS.
- Single instance: no high availability, brief downtime on each deploy.
- `/metrics` is visible to anyone allowed by the security group.
- Terraform state is local. A team would use an encrypted S3 backend with locking.
- Skipped for cost: KMS keys, VPC flow logs, detailed monitoring and long log retention (Checkov flags these).
