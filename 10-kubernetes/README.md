# Project 10: Basic Kubernetes Deployment

Runs the app from project 5 on a local Kubernetes cluster (kind):
2 copies behind one Service, with health probes and resource limits.

    you -> Service (stable address) -> Pod 1 / Pod 2 (the app containers)

## Setup (once)
    # kind (cluster in Docker) and kubectl
    curl -Lo ./kind https://kind.sigs.k8s.io/dl/v0.33.0/kind-linux-amd64
    chmod +x ./kind && sudo mv ./kind /usr/local/bin/kind
    curl -LO "https://dl.k8s.io/release/$(curl -L -s https://dl.k8s.io/release/stable.txt)/bin/linux/amd64/kubectl"
    sudo install -o root -g root -m 0755 kubectl /usr/local/bin/kubectl

## Run
    kind create cluster --name devops
    docker build -t my-app:1.0 ../05-docker-app
    kind load docker-image my-app:1.0 --name devops
    kubectl apply -f deployment.yaml -f service.yaml
    kubectl get pods
    kubectl port-forward svc/my-app 8090:80       # then: curl localhost:8090/health

## Things to try
    kubectl delete pod <one-pod-name>              # Kubernetes starts a replacement
    kubectl scale deployment my-app --replicas=4   # scale up
    kubectl logs deploy/my-app
    kubectl describe pod <pod-name>                # events show what happened
    kubectl get pods -o wide

## Clean up
    kubectl delete -f service.yaml -f deployment.yaml
    kind delete cluster --name devops

## What I learned
- Pod = one running copy; Deployment = keeps N pods running; Service = stable address
- Labels and selectors connect a Service to its pods
- Readiness probe controls traffic, liveness probe controls restarts
- Never use the :latest tag with local images; use a version tag + IfNotPresent
