# INC-003: IAM Permission Failure

## Summary
A controlled IAM failure exercise caused the CloudForge GitHub Actions deployment to fail when pushing a Docker image to Amazon ECR.

## Symptoms
- GitHub Actions deployment failed during the image push.
- Docker image layers uploaded, but the final image operation was denied.
- Deployment to EC2 did not proceed.

## Investigation
- Inspected the failed GitHub Actions deployment logs.
- Confirmed GitHub authenticated successfully through OIDC.
- Identified an AWS `AccessDenied` error for `ecr:PutImage`.

## Root Cause
The `ecr:PutImage` permission had been deliberately removed from the GitHub deployment role's IAM policy using Terraform.

## Recovery
Restore `ecr:PutImage` in `terraform/iam.tf` and apply the updated IAM policy.

## Verification
- Terraform successfully restored the `ecr:PutImage` permission.
- A fresh Docker image was built and pushed to Amazon ECR.
- GitHub Actions successfully deployed the image to EC2 through Systems Manager.
- Deployment workflow completed successfully.

## Lessons Learned
- Authentication and authorisation are different.
- OIDC establishes the identity requesting AWS access.
- IAM policies determine which AWS actions that identity can perform.
- ECR image tags are immutable, so re-running a deployment with an existing image tag may reuse the image instead of pushing a new one.