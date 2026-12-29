# Break it, fix it

For each drill: predict, break, investigate, fix, then write a short report in `incidents/`.

1. **Health failure (local):** [x] Triggered `/simulate/failure`, verified HTTP 503 from `/health`, inspected Docker status and application logs, then recovered using `/simulate/recovery` and verified HTTP 200.
2. **Bad deploy (AWS):** [x] on a branch, make `/health` return 503 only when `APP_VERSION` is not `dev`, merge, and watch the rollback. Then revert.
3. **IAM:** [x] remove `ecr:PutImage` from the deploy role, apply, deploy, read the error.
4. **Network:** [x] change `allowed_http_cidr` to a wrong IP, confirm the connection times out, restore the correct IP, and verify HTTP 200.
5. **OIDC:** [x] misspell the subject prefix. Find the failed call in CloudTrail.
6. **Kubernetes:** [x] set the memory limit to 8Mi, then point readiness at a wrong path. Use `describe` and `get events`.
7. **HTTP troubleshooting (local):** [x] Request /not-found using curl, confirm HTTP 404, inspect Docker logs using grep, and identify the missing route.
8. **AWS application outage (additional):** [x] stop the application container through SSM, investigate the outage, restart it, and verify HTTP 200.

## Answer these without notes before applying for jobs
- What happens, step by step, from `git push` to a running container?
- Why OIDC instead of access keys? What stops another repository assuming the role?
- What makes the subnet public?
- Security group versus network ACL?
- Readiness versus liveness probe? What goes wrong if liveness checks a database?
- What is in Terraform state, and why keep it out of Git?
- Why do two replicas show different incident lists, and how would you fix it?
- What would you change for real production?


### Deployment paused after infrastructure teardown

**Status:** CI verified, AWS deployment intentionally skipped.

I previously provisioned the CloudForge infrastructure using Terraform and tested the GitHub Actions deployment pipeline with AWS OIDC authentication.

I later destroyed the AWS infrastructure using `terraform destroy` to avoid ongoing cloud costs.

I verified that:
- GitHub Actions CI tests pass.
- Docker image build checks pass.
- Kubernetes checks pass.
- Terraform validation passes.
- The deployment job is skipped because `AWS_ROLE_ARN` is not configured.

The deployment workflow and OIDC configuration remain in the repository for future use.

**Lesson:** A successful CI pipeline does not necessarily mean an application has been deployed. CI validates the project, while deployment requires valid AWS credentials and available infrastructure.