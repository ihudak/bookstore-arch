---
id: STD-API-001
title: REST API conventions
status: active
tags: ["bookstore:books", "bookstore:clients", "bookstore:carts", "bookstore:storage", "bookstore:orders", "bookstore:ratings", "bookstore:payments", "bookstore:dynapay", "bookstore:ingest", "REST", "API", "springdoc-openapi"]
---
## Rule

Every BookStore service publishes its API under the `/api/v1/` prefix, exchanges JSON, reports errors as HTTP statuses raised through the shared exceptions module, and publishes its OpenAPI description with springdoc-openapi.

## Rationale

One shape for every API lets the web store, the other services and the load generator call any service the same way, and lets the ingress route every service by one rule ([STD-DEPLOY-001](STD-DEPLOY-001-kubernetes-deployment.md)). Raising errors through shared exception types keeps a given failure the same status everywhere.

## How to comply

- Map controllers under `/api/v1/`, naming the main resource after what the service serves, as `@RequestMapping("/api/v1/books")` does in `books`.
- Signal failures by throwing the shared exceptions in the `exceptions` module, each carrying its status: `BadRequestException` (400), `PurchaseForbiddenException` (403), `ResourceNotFoundException` (404), `AlreadyPaidException` (422). Add a new exception type there rather than building an error response by hand.
- Depend on `springdoc-openapi-starter-webmvc-ui`, as the root `build.gradle` does for every service.
