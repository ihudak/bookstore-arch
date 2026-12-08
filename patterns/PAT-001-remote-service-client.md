---
id: PAT-001
title: Remote service client
status: active
tags: ["bookstore:books", "bookstore:clients", "bookstore:carts", "bookstore:storage", "bookstore:orders", "bookstore:ratings", "bookstore:payments", "bookstore:dynapay", "bookstore:ingest", "RestClient", "RestTemplate", "integration"]
---
## Rule

A service sends its requests to another BookStore service only from client classes in its `repository` package, each taking its base URL from configuration, and a new client is a class of its own, named after the service it calls.

## Rationale

With every call to another service kept in client classes, the calls a service makes are easy to find, to change and to replace in tests, and a change to another service's API touches only those classes.

## How to comply

- Name the class after what it calls, such as `BookRepository` in `storage` for the books service (`storage/src/main/java/com/dynatrace/storage/repository/BookRepository.java`).
- Inject its base URL with `@Value("${http.service.<service>}")`, as [STD-OPS-002](../standards/STD-OPS-002-service-configuration.md) declares it.
- Use RestClient in a new client ([ADR-0005](../decisions/ADR-0005-restclient-for-new-service-clients.md)); an existing client keeps RestTemplate until its service is next substantially changed.
- Calls follow [ADR-0003](../decisions/ADR-0003-synchronous-rest-between-services.md): synchronous, JSON, to the callee's `/api/v1/` API.
