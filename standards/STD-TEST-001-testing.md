---
id: STD-TEST-001
title: Testing
status: active
tags: ["bookstore:books", "bookstore:clients", "bookstore:carts", "bookstore:storage", "bookstore:orders", "bookstore:ratings", "bookstore:payments", "bookstore:dynapay", "bookstore:ingest", "bookstore:web", "JUnit 5", "H2", "Karma", "Jasmine", "testing"]
---
## Rule

A backend service's tests run with JUnit 5 against an in-memory H2 database, and the web store's unit tests run with Karma and Jasmine; neither needs a running database server or another service.

## Rationale

Tests that need no external database or service run the same on a laptop, in CI and in an AI agent's sandbox, and fail only for reasons in the code under test.

## How to comply

- Backend: `spring-boot-starter-test`, JUnit Jupiter and `com.h2database:h2` as test dependencies, as the root `build.gradle` declares them; run with `./gradlew :<service>:test`.
- Calls to other services are replaced in tests, never made.
- Web: specs next to the code they test, run with `ng test`.
