# INC-005: OIDC Authentication Failure

## Summary
A deliberate change to the GitHub Actions OIDC trust policy prevented the deployment workflow from assuming its AWS IAM role.

## Symptoms
- GitHub Actions deployment failed during AWS credential configuration.
- Error: `Not authorized to perform sts:AssumeRoleWithWebIdentity`.
- No application deployment occurred.

## Investigation
- Reviewed the failed GitHub Actions deployment.
- Checked CloudTrail Event History for `AssumeRoleWithWebIdentity`.
- Found repeated `AccessDenied` events.
- Identified that the IAM role's OIDC subject condition did not match the GitHub repository identity.

## Root Cause
The `github_subject_prefix` value in Terraform was deliberately modified, causing the IAM trust policy to expect an incorrect OIDC subject.

## Recovery
- Restored the correct `github_subject_prefix` in `terraform.tfvars`.
- Applied the corrected Terraform configuration.
- Manually triggered the GitHub Actions deployment again.

## Verification
- GitHub Actions deployment completed successfully.
- AWS OIDC role assumption worked after restoring the trust policy.
- Existing EC2 application remained unaffected during the failed authentication attempt.

## Lessons
- OIDC authentication depends on an exact match between the token subject and IAM trust conditions.
- Authentication failures can be investigated using GitHub Actions logs and CloudTrail.
- Terraform allows IAM trust policies to be managed and restored consistently.