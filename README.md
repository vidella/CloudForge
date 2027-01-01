# CloudForge

### Cloud Engineering | AWS | Infrastructure as Code | CI/CD | Incident Response

CloudForge is a hands-on cloud engineering practice project built around AWS infrastructure, deployment automation, monitoring and incident troubleshooting.

The project includes controlled failure scenarios designed to reproduce operational problems, investigate their causes, practise recovery and verify that services return to a healthy state.

Each exercise is documented through incident reports, Git commits, feature branches and pull requests. This creates a traceable record of the changes made, the problems investigated, the evidence collected and the recovery steps taken.




---

## Architecture

### Application and deployment pipeline

```mermaid
flowchart TD
    A[GitHub] --> B[GitHub Actions]
    B --> C[Tests and Validation]
    C --> D[Docker Build]
    D --> E[Amazon ECR]
    B --> F[GitHub OIDC]
    F --> G[AWS IAM]
    G --> H[AWS Systems Manager]
    E --> H
    H --> I[EC2]
    I --> J[Docker Application]
    J --> K[Health Checks]
    K --> L[Rollback on Failure]
    J --> M[Prometheus]
    M --> N[Grafana]
    I --> O[CloudWatch]
```

### AWS infrastructure

```mermaid
flowchart TB
    User([Allowed IP only]) -->|HTTP :80| IGW[Internet Gateway]
    GHA[GitHub Actions] -->|OIDC| IAM[IAM deploy role]
    IAM -->|push image| ECR[Amazon ECR]
    IAM -->|send deploy command| SSM[Systems Manager<br/>Run Command]
    subgraph VPC["VPC 10.20.0.0/16"]
        subgraph Subnet["Public subnet 10.20.1.0/24, single AZ"]
            EC2["EC2 t3.micro<br/>Docker app, port 80 to 8000<br/>In: 80, out: 443, no SSH"]
        end
    end
    IGW --> EC2
    ECR -->|pull image| EC2
    SSM -->|runs deploy script| EC2
    EC2 -->|container logs| CW[CloudWatch<br/>logs and 1 alarm]
```

Prometheus, Grafana and Kubernetes run locally or in CI only, not on AWS.

---

## Technical Stack

| Area | Technologies |
|---|---|
| Cloud Infrastructure | AWS, EC2, ECR, Systems Manager |
| Networking | VPC, CIDR, subnets, routing, security groups |
| Infrastructure as Code | Terraform |
| Containers | Docker, Docker Compose |
| CI/CD | GitHub Actions |
| Identity and Access | IAM, GitHub OIDC |
| Monitoring | Prometheus, Grafana, CloudWatch |
| Operations | Linux, logs, HTTP, troubleshooting |
| Orchestration Practice | Kubernetes, kind |
| Version Control | Git, GitHub |

## Engineering Work

| Capability | Practical implementation |
|---|---|
| Infrastructure automation | Provisioned AWS resources using Terraform |
| Cloud networking | Configured VPC, subnet, routing and security groups |
| Container operations | Built, deployed and inspected Docker containers |
| CI/CD | Automated validation, image builds and deployment |
| Cloud authentication | Configured IAM roles and GitHub OIDC |
| Deployment recovery | Implemented health verification and rollback |
| Observability | Configured metrics, dashboards, alerts and logs |
| Troubleshooting | Investigated failures and verified service recovery |

## Monitoring

| Tool | Purpose |
|---|---|
| **Prometheus** | Collects application metrics and monitors availability |
| **Grafana** | Displays dashboards and manages alerts |
| **CloudWatch** | Collects AWS logs, metrics and alarms |

Application endpoints: `/health` · `/ready` · `/version` · `/metrics`

## Engineering Process and Documentation

CloudForge is built around more than successful deployments. I also use it to investigate what happens when systems fail.

The development and troubleshooting process is documented through:

- Git commits and feature branches.
- Pull requests and code changes.
- Controlled failure and recovery exercises.
- Incident reports containing investigation evidence and corrective actions.

This makes it possible to follow the engineering work, understand the problems encountered and see how changes were tested and resolved.

**See [`docs/LEARNING.md`](docs/LEARNING.md) for the documented learning journey, completed exercises, technical investigations and ongoing development.**

See [`incidents/`](incidents/) for individual incident reports.

## Run Locally

**Requirements:** Git, Docker and Docker Compose.

```bash
git clone https://github.com/vidella/CloudForge.git
cd CloudForge
cp .env.example .env
```

Set `GRAFANA_PASSWORD` in `.env`, then:

```bash
docker compose up --build -d --wait
./scripts/smoke-test.sh
```

| Service | Address |
|---|---|
| Application | http://localhost:8000 |
| Prometheus | http://localhost:9090 |
| Grafana | http://localhost:3000 |

Stop the environment:

```bash
docker compose down
```

## Open Practice Project

Anyone can clone, fork and adapt CloudForge to:

- Explore Terraform and AWS infrastructure.
- Study Docker and CI/CD workflows.
- Understand IAM and OIDC authentication.
- Inspect metrics, dashboards and logs.
- Reproduce troubleshooting exercises.
- Experiment with deployment and recovery.

Useful resources:
- [Setup and architecture](docs/SETUP.md)
- [Learning journey and exercises](docs/learning.md)
- [Incident reports](incidents/)
- [Terraform configuration](terraform/)
- [GitHub Actions workflows](.github/workflows/)

## Current Scope

CloudForge is a portfolio and practice environment, not a production-ready platform.

- Single EC2 application instance.
- HTTP rather than HTTPS.
- No persistent application database.
- Local Terraform state.
- Kubernetes used for local and CI practice, not AWS hosting.

AWS deployment requires your own account and configuration. Resources may incur charges. Review the Terraform configuration and destroy resources when finished.

---

## Project Focus

**Build infrastructure. Understand the system. Investigate failures. Verify recovery. Document the work.**

CloudForge brings together AWS infrastructure, automation and operational troubleshooting. Each incident is documented with its symptoms, investigation, findings and recovery steps, allowing others to explore the implementation and use it for their own practice.