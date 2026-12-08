---
id: STD-OPS-001
title: Health and probes
status: active
tags: ["bookstore:books", "bookstore:clients", "bookstore:carts", "bookstore:storage", "bookstore:orders", "bookstore:ratings", "bookstore:payments", "bookstore:dynapay", "bookstore:ingest", "Spring Boot Actuator", "Kubernetes", "operations"]
---
## Rule

Every BookStore backend service exposes Spring Boot Actuator's `health` and `info` endpoints with liveness and readiness probes enabled, and its Kubernetes deployment checks both probes.

## Rationale

Kubernetes restarts a service only when its liveness probe fails and routes traffic to it only when its readiness probe passes. Without both, a stuck service keeps receiving requests and a starting one receives them too early.

## How to comply

- In the service's `application.properties`: `management.endpoints.web.exposure.include=health,info`, `management.endpoint.health.probes.enabled=true`, `management.health.livenessState.enabled=true` and `management.health.readinessState.enabled=true`.
- In its deployment: a `livenessProbe` on `/actuator/health/liveness` and a `readinessProbe` on `/actuator/health/readiness`, both on port 8080, as `k8s/books.yaml` has them.
- Expose no other Actuator endpoint without an ADR.
