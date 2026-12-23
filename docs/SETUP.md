# Setup: from zip to deployed

Do one step at a time and screenshot each success. You need: GitHub account, AWS account, Docker, Terraform, AWS CLI, GitHub CLI.

**Cost:** the EC2 instance, its public IPv4 address and disk are billable (free-tier coverage depends on your account). Set an AWS Budget alert first, and destroy when you are not using it.

## 1. Run it locally
Follow "Run locally" in the README, then `python -m unittest discover -s tests -v`.

## 2. Push to GitHub and get CI green
Run `terraform -chdir=terraform fmt` before the first commit, and `terraform -chdir=terraform init` so you also commit `.terraform.lock.hcl`. Push to a new repository on `main`. Fix every red job before moving on.

## 3. Create the AWS resources
Create a repository environment named `production` (Settings > Environments) and restrict it to the `main` branch.

Get your OIDC subject prefix (newer repositories include numeric IDs):

```bash
gh api repos/OWNER/REPO/actions/oidc/customization/sub --jq .sub_claim_prefix
```

Then:

```bash
cd terraform
cp terraform.tfvars.example terraform.tfvars   # fill in your IP and the prefix
aws sts get-caller-identity
terraform init
terraform plan                                 # read every resource
terraform apply
```

## 4. Connect GitHub
In Settings > Secrets and variables > Actions > **Variables**, add `AWS_REGION`, `AWS_ROLE_ARN`, `ECR_REPOSITORY`, `INSTANCE_ID` and `LOG_GROUP` using the `terraform output` values.

Wait a few minutes for the instance to appear in Systems Manager, then run the **Deploy** workflow. Open the `app_url` output from the IP you allowed.

## 5. Clean up
```bash
terraform destroy
```
Delete the `AWS_ROLE_ARN` variable so later pushes skip the deploy job.
