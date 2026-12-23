# Kubernetes (local, with kind)

CI creates a throwaway cluster and deploys these manifests on every run. To do the same on your machine (needs Docker, kind and kubectl), from the repository root:

```bash
kind create cluster --name lab
docker build -t cloudops-lab:local app
kind load docker-image cloudops-lab:local --name lab
kubectl apply -f kubernetes/deployment.yaml
kubectl rollout status deployment/cloudops-app
kubectl port-forward service/cloudops-app 8000:8000
```

Clean up with `kind delete cluster --name lab`.

Note: the two replicas each keep their own incident list in memory, so reads can disagree. A shared database would fix that.
