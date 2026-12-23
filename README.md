# CloudOps Lab

A small incident-tracking API with the full path around it: tests, a scanned container image, a keyless GitHub Actions deploy to AWS, and monitoring. The app is deliberately tiny so the focus stays on operating it.

## Architecture

```text
git push ─> GitHub Actions: unit tests ─ terraform validate ─ image scan ─ kind deploy
                 │ all pass (main only)
                 ├─ OIDC ─> short-lived AWS role
                 ├─> Amazon ECR (image tagged with the commit SHA)
                 └─> Systems Manager ─> EC2: pull, run, health check, roll back on failure

AWS VPC 10.20.0.0/16
  Internet Gateway ─> public subnet 10.20.1.0/24 ─> EC2 (port 80 from one IP, no SSH)
                                                      └─> CloudWatch Logs + status alarm
```

## What is where

| Area | Implementation | Files |
|---|---|---|
| CI/CD | Test, validate, scan, deploy with rollback | `.github/workflows/`, `scripts/deploy-on-host.sh` |
| Infrastructure as Code | VPC, EC2, ECR, IAM, CloudWatch in Terraform | `terraform/` |
| Containers | Non-root image, Docker Compose stack | `app/Dockerfile`, `compose.yaml` |
| Kubernetes | 2 replicas, probes, limits, hardened pod, run in kind | `kubernetes/` |
| API | Health, readiness, version, metrics, token-protected writes | `app/server.py`, `tests/` |
| IAM and security | OIDC, scoped roles, documented gaps | `terraform/iam.tf`, `security/checklist.md` |
| Networking | Own VPC, route table, security group rules | `terraform/network.tf` |
| Operations | Prometheus, Grafana, runbook, incident report | `monitoring/`, `runbooks/`, `incidents/` |

Kubernetes is exercised locally and in CI only. The AWS deployment runs a single container on EC2 to keep cost low.
cc
## Run locally

```bash
cp .env.example .env        # set GRAFANA_PASSWORD
docker compose up --build -d --wait
./scripts/smoke-test.sh
```

App: http://localhost:8000 · Prometheus: http://localhost:9090 · Grafana: http://localhost:3000

## API

| Method | Path | Notes |
|---|---|---|
| GET | `/health`, `/ready`, `/version`, `/metrics` | operational endpoints |
| GET | `/api/incidents` | list incidents |
| POST | `/api/incidents` | `{"title": "..."}` with `Authorization: Bearer $API_TOKEN` |

Data is held in memory: it is lost on restart and not shared between replicas.

## Deploy to AWS

See [docs/SETUP.md](docs/SETUP.md). It costs money while running; `terraform destroy` removes it.

## Limitations

No TLS, one instance, local Terraform state, no database. Details in [security/checklist.md](security/checklist.md).
