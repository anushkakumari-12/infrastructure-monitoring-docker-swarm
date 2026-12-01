# Infrastructure Monitoring & Auto Scaling using Docker Swarm

A containerized Flask application with infrastructure monitoring and CPU-based auto-scaling using Docker Swarm.

## Project Overview

This project demonstrates how an application can be deployed using Docker Swarm, monitored through Prometheus and cAdvisor, and visualized using Grafana.

A Python-based autoscaling script checks CPU usage and adjusts the number of application replicas based on configured thresholds.

## Tech Stack

- Docker & Docker Swarm
- Python & Flask
- Prometheus
- cAdvisor
- Grafana

## Architecture & Components

| Component | Purpose |
|---|---|
| Flask | Runs the application and provides a load-testing endpoint |
| Docker Swarm | Manages and deploys application containers |
| cAdvisor | Monitors container resource usage |
| Prometheus | Collects and stores monitoring metrics |
| Grafana | Visualizes monitoring data |
| AutoScaler | Checks CPU usage and adjusts application replicas |

## Features

- Containerized Flask application
- Docker Swarm deployment
- Container resource monitoring
- Prometheus metric collection
- Grafana monitoring dashboard
- CPU-based replica scaling
- Load testing and scaling demonstration

## Monitoring Dashboard

## Project Screenshots

## Project Screenshots

### Grafana Monitoring Dashboard
![Grafana Dashboard](./grafana-dashboard.png.png)

### Docker Swarm Services
![Docker Services](./docker-services.png.png)

### Prometheus Monitoring Targets
![Prometheus Targets](./prometheus-targets.png.png)

The Grafana dashboard visualizes:

- Flask application CPU usage
- Container memory usage
- Container count

## Auto Scaling

The Python autoscaling script monitors CPU usage and compares it with configured thresholds.

When the scaling conditions are met, the script can increase or decrease the number of Flask application replicas using Docker Swarm.

## Project Outcome

Implemented a container-based infrastructure monitoring setup with a Grafana dashboard and demonstrated CPU-based automatic replica scaling.

## Learning Outcomes

- Container orchestration using Docker Swarm
- Infrastructure monitoring
- Prometheus metrics
- Grafana visualization
- Python automation
- Basic autoscaling concepts

## Future Improvements

- Cloud deployment
- CI/CD pipeline integration
- Alerting and notifications
- Improved scaling policies

---

Developed as a DevOps learning project.
