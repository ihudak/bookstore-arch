---
id: ADR-0002
title: One database per service
status: accepted
date: 2026-12-08
deciders: ["BookStore architecture group"]
tags: ["bookstore:books", "bookstore:clients", "bookstore:carts", "bookstore:storage", "bookstore:orders", "bookstore:ratings", "bookstore:payments", "bookstore:dynapay", "bookstore:ingest", "PostgreSQL", "MySQL", "data ownership"]
---
## Context

Every BookStore service keeps its data in a database of its own: `dt_books_books`, `dt_books_storage`, `dt_books_orders` and `dt_books_ingest` on the shared PostgreSQL server, and `dt_books_clients`, `dt_books_carts`, `dt_books_ratings`, `dt_books_payments` and `dt_books_dynapays` on the shared MySQL server. Services already reach each other's data only through REST calls ([ADR-0003](ADR-0003-synchronous-rest-between-services.md)), and refer to a book by its ISBN, a client by its e-mail and an order by its id.

Nothing written down said this had to stay true. A service that read another's tables directly would save a REST call and couple the two services' schemas for good.

## Decision

Each BookStore service owns its own database, which no other service connects to: other services reach that data only through the owning service's REST API, and refer to another service's entities by the key that API publishes — a natural key, such as a book's ISBN or a client's e-mail, or an order's id — never by a foreign key into another service's database.

Sharing a database server between services is allowed; sharing a database is not.

## Consequences

- A service can change its schema without coordinating with any other team, as long as its API stays compatible.
- A new service brings its own database, in PostgreSQL ([ADR-0004](ADR-0004-postgresql-for-new-databases.md)).
- No query joins across services: data that needs another service's entities is fetched through that service's API, at the cost of a network call.
- Consistency across services is eventual where a change in one service has to reach another; each service decides how it recovers from a lost call.

## Glossary terms

- **Natural key**: added to [GLOSSARY.md](../GLOSSARY.md).
