# Kubernetes Manifest Project

A hands-on Kubernetes project for creating, deploying, exposing, and managing resources with YAML manifests.

The project is developed on an AWS EC2 instance running Ubuntu and monitored with Lens. It is version-controlled with Git and GitHub.

## Project overview

This project builds practical Kubernetes and DevOps skills through exercises with Pods, ReplicaSets, Deployments, StatefulSets, Services, NodePort, LoadBalancer, and persistent storage.

The manifests and documentation are expanded as new Kubernetes concepts are learned.

## Environment

- AWS EC2
- Ubuntu Linux
- Kubernetes and `kubectl`
- Lens
- YAML
- Git and GitHub

## Project structure

```text
kubernetes-manifest/
├── .github/
│   └── workflows/
│       └── validate-manifests.yml
├── docs/
│   ├── architecture.md
│   ├── deployment.md
│   └── lessons-learned.md
├── manifests/
│   ├── deployment.yaml
│   ├── elearning-pod.yaml
│   ├── headless.yaml
│   ├── loadbalancer-service.yaml
│   ├── nodeport-service.yaml
│   ├── pv.yaml
│   ├── replicaset.yaml
│   ├── service-elearning.yaml
│   └── statefulset.yaml
├── screenshots/
├── scripts/
│   └── validate_manifests.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Validate Kubernetes manifests

The Python validator checks YAML files in `manifests/`. It reports invalid YAML, missing required resource fields (`apiVersion`, `kind`, or `metadata.name`), and container images that use the `latest` tag.

### Run locally

From the repository root, create and activate a virtual environment, install the dependencies, and run the validator:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/validate_manifests.py
```

On Windows, activate the virtual environment with `.venv/Scripts/Activate.ps1` instead of the `source` command.

The validator exits with a non-zero status if it finds an issue. The GitHub Actions workflow runs it on pushes and pull requests.

### Screenshots

![Manifest validator passing locally](screenshots/python-manifest-validator/01-validator-first-success.png)

![GitHub Actions validation passing](screenshots/python-manifest-validator/02-github-actions-passed.png)

![Pull request merged](screenshots/python-manifest-validator/03-pull-request-merged.png)
