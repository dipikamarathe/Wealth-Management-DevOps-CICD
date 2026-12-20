# Wealth Management Platform – AWS DevOps CI/CD Project

## Project Overview
This project demonstrates a CI/CD pipeline for a Wealth Management Platform using Jenkins, Docker, Git and Python.

## Technologies Used
- AWS (Learning and Practice)
- Python and Flask
- Docker and Docker Compose
- Jenkins
- Git and GitHub
- Pytest
- MySQL
- PowerShell

## Project Structure
- `app/` – Flask application
- `database/` – MySQL initialization scripts
- `docker/` – Dockerfile
- `tests/` – Automated tests
- `compose.yaml` – Multi-container configuration
- `Jenkinsfile` – CI/CD pipeline definition

## CI/CD Pipeline
The Jenkins pipeline performs:
1. Build stage
2. Automated testing using Pytest
3. Deployment stage (currently a demonstration step)
4. Docker environment check
5. Docker image build

## Run Locally
```bash
docker compose up -d --build
```

Open:
- http://localhost:5000
- http://localhost:5000/health
- http://localhost:5000/customers

## Testing
```bash
py -m pytest tests/test_app.py -v
```

## Purpose
Hands-on AWS DevOps learning project focused on containerization, CI/CD automation, testing and application deployment workflows.

**Note:** This is a personal learning and practice project.
