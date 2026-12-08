---
id: RA-001
title: BookStore system context
status: active
tags: ["bookstore:books", "bookstore:clients", "bookstore:carts", "bookstore:storage", "bookstore:orders", "bookstore:ratings", "bookstore:payments", "bookstore:dynapay", "bookstore:ingest", "bookstore:web", "Kubernetes", "ingress-nginx", "PostgreSQL", "MySQL", "AWS Lambda", "system context"]
---
## Rule

New services and integrations fit into this context: they follow its conventions, and the services table below gains a row for each new service.

## Context diagram

```mermaid
flowchart LR
    browser([Shopper's browser]) --> ingress[ingress-nginx]
    ingress -- "/" --> web[web store]
    ingress -- "/api/*" --> backend

    subgraph backend [Backend services, each with OneAgent or an OpenTelemetry agent]
        books
        clients
        carts
        storage
        orders
        ratings
        payments
        dynapay
        ingest[ingest load generator]
    end

    carts --> books
    carts --> clients
    storage --> books
    orders --> books
    orders --> clients
    orders --> payments
    orders --> storage
    ratings --> books
    ratings --> clients
    payments --> dynapay
    dynapay --> lambda[bank-check function on AWS Lambda]
    ingest -. exercises every service .-> backend

    books --> pg[(PostgreSQL server)]
    storage --> pg
    orders --> pg
    ingest --> pg
    clients --> mysql[(MySQL server)]
    carts --> mysql
    ratings --> mysql
    payments --> mysql
    dynapay --> mysql
```

Arrows between services are synchronous REST calls ([ADR-0003](../decisions/ADR-0003-synchronous-rest-between-services.md)). Each service has a database of its own on one of the two shared servers ([ADR-0002](../decisions/ADR-0002-one-database-per-service.md)).

## Services

| Service | Kubernetes service port | Ingress path | Database | Calls |
|---|---|---|---|---|
| clients | 81 | `/api/clients/` | MySQL `dt_books_clients` | none |
| books | 82 | `/api/books/` | PostgreSQL `dt_books_books` | none |
| carts | 83 | `/api/carts/` | MySQL `dt_books_carts` | books, clients |
| storage | 84 | `/api/storage/` | PostgreSQL `dt_books_storage` | books |
| orders | 85 | `/api/orders/` | PostgreSQL `dt_books_orders` | books, clients, payments, storage |
| payments | 86 | `/api/payments/` | MySQL `dt_books_payments` | dynapay |
| dynapay | 87 | `/api/dynapay/` | MySQL `dt_books_dynapays` | the bank-check function on AWS Lambda |
| ratings | 88 | `/api/ratings/` | MySQL `dt_books_ratings` | books, clients |
| ingest | 89 | `/api/ingest/` | PostgreSQL `dt_books_ingest` | every other backend service |
| web | 90 | `/` | none | every backend service, from the browser |

Ports, paths and databases follow [STD-DEPLOY-001](../standards/STD-DEPLOY-001-kubernetes-deployment.md); the list of calls is each service's `http.service.*` configuration ([STD-OPS-002](../standards/STD-OPS-002-service-configuration.md)).
