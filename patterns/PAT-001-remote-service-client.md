---
id: PAT-001
title: Remote service client
status: active
tags: ["bookstore:books", "bookstore:clients", "bookstore:carts", "bookstore:storage", "bookstore:orders", "bookstore:ratings", "bookstore:payments", "bookstore:dynapay", "bookstore:ingest", "RestClient", "RestTemplate", "integration"]
---
## Rule

A service calls each other BookStore service through one client class of its own, in its `repository` package, which takes its base URL from configuration and is the only place the calling service sends requests to that service from.

## Rationale

With one client per remote service, the calls a service makes are easy to find, to change and to replace in tests, and a change to another service's API touches one class.

## How to comply

- Name the class after what it calls, such as `BookRepository` in `storage` for the books service (`storage/src/main/java/com/dynatrace/storage/repository/BookRepository.java`).
- Inject its base URL with `@Value("${http.service.<service>}")`, as [STD-OPS-002](../standards/STD-OPS-002-service-configuration.md) declares it.
- Use RestClient in a new client ([ADR-0005](../decisions/ADR-0005-restclient-for-new-service-clients.md)); an existing client keeps RestTemplate until its service is next substantially changed.
- Calls follow [ADR-0003](../decisions/ADR-0003-synchronous-rest-between-services.md): synchronous, JSON, to the callee's `/api/v1/` API.
