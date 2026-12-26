# INC-006: Kubernetes Memory and Readiness Failures

## Summary
Two controlled Kubernetes failure scenarios were tested locally using Minikube: an insufficient memory limit and an incorrect readiness probe path.

## Scenario 1: Memory Limit Failure

### Symptoms
- Set the Nginx container memory limit to `1Mi`.
- Pod remained in `ContainerCreating`.
- Kubernetes repeatedly reported `FailedCreatePodSandBox`.

### Investigation
Inspected pod events using `kubectl describe pod`.

Found:
`container init was OOM-killed (memory limit too low?)`

### Root Cause
The 1Mi memory limit was insufficient for the container runtime to start Nginx.

### Recovery
Restored the memory limit to `64Mi`.

### Verification
- New pod reached `1/1 Running`.
- Deployment rollout completed successfully.

## Scenario 2: Readiness Probe Failure

### Symptoms
- Nginx container remained `Running`.
- Pod readiness showed `0/1`.
- Container restart count remained zero.

### Investigation
Inspected pod conditions and events.

Found:
`Readiness probe failed: HTTP probe failed with statuscode: 404`

### Root Cause
The readiness probe checked `/wrong-path`, which Nginx did not serve successfully.

### Recovery
Changed the readiness probe path to `/`.

### Verification
- New pod reached `1/1 Running`.
- Deployment showed `1/1 READY` and `1/1 AVAILABLE`.

## Lessons
- Memory limits control how much memory a container can use.
- Insufficient memory can prevent a container from starting.
- Readiness probes determine whether a pod is ready to receive Service traffic.
- A running container is not necessarily a ready application.
- `kubectl describe` and pod events provide useful troubleshooting evidence.

## Environment
Local Kubernetes cluster running on Minikube with Docker driver.