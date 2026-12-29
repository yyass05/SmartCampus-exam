# SmartCampus Ticket Service — TP deliverable

This project contains the corrected container, Compose, Kubernetes API Deployment and Service, and NGINX gateway configuration for the SmartCampus practical task.

## Run with Docker Compose

1. Copy `.env.example` to `.env` and set a private `POSTGRES_PASSWORD`.
2. Start the services with `docker compose up --build -d`.
3. Check `http://localhost:5000/health` and `http://localhost:5000/version`.
4. Stop the services with `docker compose down` (use `docker compose down -v` only if you intentionally want to erase the database volume).

## Kubernetes lab

The API manifests expect the teacher-provisioned `exam` namespace, `api-config` ConfigMap and `api-secret` Secret. Build/tag and load the image as `ticket-service:2.0.0` in the `exam` kind cluster, apply `k8s/deployment.yaml` and `k8s/service.yaml`, then apply `k8s/gateway-config.yaml` so the pre-provisioned gateway can route `/api/` to the `api` Service. The gateway checks `X-API-Key: campus-key`.

## Configuration notes

- Compose uses the service DNS name `db`; it does not publish the database port.
- The API listens on port 5000 in the container and readiness uses its `/health` endpoint.
- The Kubernetes selector and pod labels both use `app: ticket`.
- Store actual passwords in a local ignored `.env` or the supplied Kubernetes Secret. Never commit them.
