# CloudForge

### Cloud Engineering | AWS | Infrastructure as Code | CI/CD | Incident Response

CloudForge is a hands-on cloud engineering practice project built around AWS infrastructure, deployment automation, monitoring and incident troubleshooting.

The project includes controlled failure scenarios designed to reproduce operational problems, investigate their causes, practise recovery and verify that services return to a healthy state.

Each exercise is documented through incident reports, Git commits, feature branches and pull requests. This creates a traceable record of the changes made, the problems investigated, the evidence collected and the recovery steps taken.

Developed with AI-assisted tooling, CloudForge also involves reverse engineering and hands-on testing to understand how its components work and how they interact.

The repository is public so others can explore the implementation, reproduce the exercises, adapt the environment and use it for their own practice.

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
    Internet --> IGW[Internet Gateway]
    subgraph VPC[AWS VPC]
        subgraph Subnet[Public Subnet]
            SG[Security Group]
            EC2[EC2 Instance]
            App[Docker Application]
            SG --> EC2 --> App
        end
    end
    IGW --> SG
    SSM[Systems Manager] --> EC2
    EC2 --> CW[CloudWatch]
```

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

<box>
  <grid columns={3} gap={2}>
    <grid-item>
      **Prometheus**
      <text color="secondary" size="xs">Metrics and availability</text>
    </grid-item>
    <grid-item>
      **Grafana**
      <text color="secondary" size="xs">Dashboards and alerts</text>
    </grid-item>
    <grid-item>
      **CloudWatch**
      <text color="secondary" size="xs">AWS logs and alarms</text>
    </grid-item>
  </grid>
</box>

Application endpoints: `/health` · `/ready` · `/version` · `/metrics`

## Engineering Process and Documentation

CloudForge is built around more than successful deployments. I also use it to investigate what happens when systems fail.

The development and troubleshooting process is documented through:

- Git commits and feature branches.
- Pull requests and code changes.
- Controlled failure and recovery exercises.
- Incident reports containing investigation evidence and corrective actions.

This makes it possible to follow the engineering work, understand the problems encountered and see how changes were tested and resolved.

**See [`docs/learning.md`](docs/learning.md) for the documented learning journey, completed exercises, technical investigations and ongoing development.**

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