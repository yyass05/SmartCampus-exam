# SmartCampus TP report

## Corrections made

- Docker image uses the slim Python 3.12 base, installs pinned dependencies without keeping the pip cache, and serves Flask through Gunicorn on port 5000.
- Compose connects the API to PostgreSQL through the `db` service name, waits for the database health check, persists database data, and avoids publishing the database port.
- Kubernetes API replicas, image, port, matching labels, Service target port, and HTTP readiness probe are configured consistently.
- NGINX retains the API-key check and forwards API traffic to the Kubernetes Service `api` on port 5000.
- `.env.example` contains a placeholder only; private passwords and the teacher image archive are not included.

## Verification record

The supplied starter and requested configuration were reviewed. Runtime checks and screenshots must be captured in the instructor-provisioned Codespace because its setup creates the required `kind` cluster, loads the teacher-provided image archive, and provisions the database and gateway. Do not report a successful deployment until the environment checks and service requests have actually succeeded.

## Evidence to capture in the Codespace

1. `bash check_environment.sh` showing the prepared cluster.
2. Kubernetes rollout status for `db`, `api`, and `gateway`.
3. Successful `/health` and `/version` responses through the gateway, including an API request without the required key returning 401.
4. A successful ticket creation and listing request.

## Runtime verification (2026-12-29)

Setup and environment checks passed in the Codespace.
Kubernetes API and gateway deployments rolled out successfully.
Private gateway checks returned HTTP 200; API version returned 2.0.0.
The instructor image archive and setup files were not committed.
