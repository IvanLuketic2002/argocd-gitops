# ArgoCD GitOps Platform

GitOps-based deployment platform using ArgoCD. Git repository is the single source of truth — every change pushed to GitHub is automatically detected and deployed to Kubernetes without manual intervention.

## Architecture

```
Developer pushes to GitHub
        │
        ▼
ArgoCD watches repository
        │
        ▼
Detects diff between Git state and cluster state
        │
        ▼
Automatically syncs Kubernetes cluster
        │
        ▼
Application deployed/updated
```

## GitOps Flow

1. Developer changes `manifests/deployment.yml` (e.g. updates image version)
2. Pushes to GitHub main branch
3. ArgoCD detects the change within seconds
4. ArgoCD automatically applies the new manifest to the cluster
5. Application is updated with zero manual steps

## Features
- Automatic sync on every GitHub push
- Self-healing (reverts manual cluster changes)
- Drift detection between Git and cluster state
- Rollback by reverting a Git commit
- ArgoCD UI for visual deployment tracking

## Tech Stack
- **ArgoCD** - GitOps continuous delivery
- **Kubernetes (k3d)** - Local cluster
- **FastAPI** - Demo microservice
- **Docker** - Containerization
- **DockerHub** - Container registry

## Quick Start

```bash
# Install k3d and create cluster
k3d cluster create k8s-platform

# Install ArgoCD
kubectl create namespace argocd
kubectl apply -n argocd -f https://raw.githubusercontent.com/argoproj/argo-cd/stable/manifests/install.yaml

# Get admin password
kubectl -n argocd get secret argocd-initial-admin-secret -o jsonpath="{.data.password}" | base64 -d

# Port forward ArgoCD UI
kubectl port-forward svc/argocd-server -n argocd 8080:443

# Apply ArgoCD Application
kubectl apply -f argocd-app.yml
```

Open https://localhost:8080 (admin / password from above)

## Demo - Update Application

```bash
# Change image version in manifests/deployment.yml
# Push to GitHub
git add .
git commit -m "Update to version 2.0.0"
git push origin main

# Watch ArgoCD UI automatically sync within seconds
```

## Cost
$0 - Runs entirely on local k3d cluster
