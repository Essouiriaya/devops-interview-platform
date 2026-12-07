# 🚀 DevOps Interview Platform

<p align="center">
  <strong>An AI-Powered Interview Preparation Platform with an Automated DevSecOps Infrastructure</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python" />
  <img src="https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi" />
  <img src="https://img.shields.io/badge/React-Frontend-61DAFB?logo=react" />
  <img src="https://img.shields.io/badge/Docker-Containerization-2496ED?logo=docker" />
  <img src="https://img.shields.io/badge/Kubernetes-K3s-326CE5?logo=kubernetes" />
  <img src="https://img.shields.io/badge/Jenkins-CI%2FCD-D24939?logo=jenkins" />
  <img src="https://img.shields.io/badge/Monitoring-Prometheus%20%7C%20Grafana-orange" />
</p>

---

## 📌 Overview

**DevOps Interview Platform** is an AI-powered web application designed to help candidates prepare for technical interviews.

The platform generates technical interview questions and evaluates users' answers through an intelligent workflow based on **Retrieval-Augmented Generation (RAG)**.

Beyond application development, this project implements a complete **DevSecOps and Cloud-Native environment**, covering containerization, CI/CD automation, Kubernetes orchestration, security scanning, monitoring, centralized logging, and email alerting.

The main objective is to demonstrate how an AI-powered application can be developed, deployed, secured, monitored, and maintained throughout its lifecycle.

## ✨ Key Features

### 🤖 AI-Powered Interview Preparation
- Generate technical interview questions.
- Evaluate candidate answers.
- Provide intelligent feedback.
- Support multiple technical domains.
- Use RAG to retrieve relevant contextual information.

### 📚 Supported Domains
- Python
- Java
- DevOps
- Data Science
- Machine Learning
- SQL

### ⚙️ DevOps & Infrastructure
- Containerized application services using Docker.
- Kubernetes deployment using K3s.
- Automated CI/CD pipeline with Jenkins.
- Application health checks.
- Service orchestration and management.

### 🔐 DevSecOps & Code Quality
- **SonarQube:** Static code analysis and code quality monitoring.
- **Gitleaks:** Secret detection.
- **Trivy:** Container image vulnerability scanning.

### 📊 Monitoring & Observability
- **Prometheus:** Metrics collection.
- **Grafana:** Monitoring dashboards and visualization.
- **Loki:** Centralized log aggregation.
- **Grafana Alloy:** Log collection and forwarding.
- **Alertmanager:** Alert management and email notifications.

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Backend | Python, FastAPI |
| Frontend | React, Nginx |
| Relational Database | PostgreSQL |
| Vector Database | Qdrant |
| AI Architecture | RAG |
| Containerization | Docker |
| Orchestration | Kubernetes (K3s) |
| CI/CD | Jenkins |
| Code Quality | SonarQube |
| Security Scanning | Gitleaks, Trivy |
| Metrics | Prometheus |
| Dashboards | Grafana |
| Logging | Loki, Grafana Alloy |
| Alerting | Alertmanager, Email Notifications |

---

## 🏗️ System Architecture

The platform is organized into several interconnected layers.

```mermaid
flowchart LR
    U["👤 User"] --> F["React Frontend"]
    F --> N["Nginx"]
    N --> B["FastAPI Backend"]

    B --> AI["AI / RAG Engine"]
    B --> DB[("PostgreSQL")]
    AI --> Q[("Qdrant")]

    subgraph K8S["Kubernetes - K3s"]
        F
        N
        B
        DB
        AI
        Q
    end

    subgraph MON["Monitoring & Observability"]
        P["Prometheus"]
        G["Grafana"]
        L["Loki"]
        A["Grafana Alloy"]
        AM["Alertmanager"]
    end

    B -. Metrics .-> P
    K8S -. Logs .-> A
    A --> L
    P --> G
    L --> G
    P --> AM
    AM --> E["📧 Email Notifications"]
```

### CI/CD and DevSecOps Pipeline

```mermaid
flowchart TD
    DEV["👩‍💻 Developers"] --> GIT["GitHub Repository"]
    GIT --> J["Jenkins Pipeline"]

    J --> TEST["Build & Tests"]
    TEST --> SONAR["SonarQube Analysis"]
    SONAR --> SECRET["Gitleaks Scan"]
    SECRET --> TRIVY["Trivy Security Scan"]

    TRIVY --> BUILD["Docker Image Build"]
    BUILD --> REG["Container Registry"]
    REG --> DEPLOY["Kubernetes Deployment"]

    DEPLOY --> MON["Prometheus & Grafana"]
    DEPLOY --> LOG["Alloy & Loki"]
    MON --> ALERT["Alertmanager"]
    ALERT --> EMAIL["Email Notifications"]
```

---

## 🔄 Application Workflow

1. The candidate accesses the platform through the React frontend.
2. The frontend communicates with the FastAPI backend.
3. The candidate selects a technical domain.
4. The backend generates relevant interview questions using the AI/RAG workflow.
5. The candidate submits an answer.
6. The backend evaluates the answer and generates feedback.
7. Application data is managed through PostgreSQL and Qdrant.
8. Prometheus collects application metrics while Alloy forwards logs to Loki.
9. Grafana provides centralized dashboards for monitoring.
10. Alertmanager handles configured alerts and sends email notifications.

---

## ☸️ Kubernetes Deployment

The application is deployed on a Kubernetes cluster powered by **K3s**.

The infrastructure includes:

- Backend Deployment and Service.
- Frontend Deployment and Service.
- PostgreSQL.
- Qdrant.
- Kubernetes Ingress managed by Traefik.
- Monitoring components deployed in a dedicated namespace.

### Main Kubernetes Components

| Component | Responsibility |
|---|---|
| Frontend | User interface |
| Backend | API and application logic |
| PostgreSQL | Persistent relational data |
| Qdrant | Vector search |
| Ingress / Traefik | External application access |
| Prometheus | Metrics collection |
| Grafana | Metrics and log visualization |
| Loki | Centralized logging |
| Alloy | Log collection |
| Alertmanager | Alert notifications |

---

## 📈 Monitoring & Observability

Observability is a major part of this project.

### Metrics Monitoring
Prometheus collects metrics from the application and monitoring infrastructure.

Grafana dashboards provide visibility into:
- Application availability.
- Backend metrics.
- Kubernetes resources.
- Service health.

### Centralized Logging
Grafana Alloy collects application logs and forwards them to Loki.

Logs can then be explored and filtered through Grafana.

### Email Alerting
Alertmanager is configured to manage alerts and send email notifications when configured alert conditions are triggered.

This helps improve visibility into infrastructure and application issues.

---

## 🔒 Security & Quality

Security checks are integrated into the development workflow:

| Tool | Purpose |
|---|---|
| SonarQube | Code quality and static analysis |
| Gitleaks | Detect exposed secrets |
| Trivy | Scan container images for vulnerabilities |

The objective is to integrate security checks into the CI/CD lifecycle rather than treating security as a final step.

---

## 🚀 Getting Started

### Prerequisites

Before deploying the project, make sure you have:

- Git
- Docker
- Docker Compose (if using the local Compose setup)
- Kubernetes / K3s
- kubectl
- Jenkins
- Access to a container registry

### Clone the Repository

```bash
git clone https://github.com/Essouiriaya/devops-interview-platform.git

cd devops-interview-platform
```

### Configure Environment Variables

Configure the required application environment variables before starting the services.

Typical configuration includes:

- Database connection settings.
- Qdrant connection settings.
- AI / LLM configuration.
- CORS allowed origins.
- Application settings.

**Important:** Do not commit `.env` files, API keys, passwords, or other sensitive credentials to GitHub.

### Deploy on Kubernetes

Once the Kubernetes cluster is available and the required configuration and container images are prepared:

```bash
kubectl get nodes
```

Check the application namespace:

```bash
kubectl get pods -n devops
```

Check the services:

```bash
kubectl get svc -n devops
```

Check the ingress:

```bash
kubectl get ingress -n devops
```

Check application logs:

```bash
kubectl logs deployment/backend -n devops
```

---

## 🩺 API Endpoints

The backend exposes a REST API through FastAPI.

| Endpoint | Method | Description |
|---|---|---|
| `/api/health` | GET | Application health check |
| `/api/domains` | GET | Retrieve available technical domains |
| `/api/questions/generate` | POST | Generate interview questions |
| `/api/answers/evaluate` | POST | Evaluate candidate answers |
| `/api/sessions` | GET / POST | Manage interview sessions |
| `/metrics` | GET | Prometheus metrics |

The interactive API documentation is available through FastAPI Swagger UI when enabled:

```text
http://localhost:8000/docs
```

---

## 📊 Project Objectives & Learning Outcomes

Through this project, we gained practical experience in:

- Building and integrating a full-stack AI application.
- Implementing RAG-based workflows.
- Designing REST APIs using FastAPI.
- Working with relational and vector databases.
- Containerizing applications using Docker.
- Deploying and managing services with Kubernetes.
- Automating CI/CD pipelines with Jenkins.
- Integrating security and code quality tools.
- Implementing monitoring and centralized logging.
- Configuring alerting and email notifications.
- Troubleshooting real-world deployment and networking issues.

---

## 👩‍💻 Contributors

This project was developed collaboratively by:

- **Aya Essouiri**
- **Taouni Ouiam**

We worked together on the development and integration of the platform and its DevOps infrastructure.

---

## 🔗 Repository

GitHub: [DevOps Interview Platform](https://github.com/Essouiriaya/devops-interview-platform)

---

## ⭐ Acknowledgements

This project represents our practical exploration of **Artificial Intelligence, DevOps, DevSecOps, Kubernetes, and Cloud-Native technologies**.

We welcome feedback, suggestions, and contributions!

**If you find this project interesting, don't forget to give it a ⭐!**
