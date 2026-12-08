---
id: ADR-0003
title: Services talk synchronously over REST
status: accepted
date: 2026-12-08
deciders: ["BookStore architecture group"]
tags: ["bookstore:books", "bookstore:clients", "bookstore:carts", "bookstore:storage", "bookstore:orders", "bookstore:ratings", "bookstore:payments", "bookstore:dynapay", "bookstore:ingest", "bookstore:web", "REST", "RestTemplate", "RestClient", "integration"]
---
## Context

BookStore's services call each other over HTTP: each service reaches another through client classes in its `repository` package, which send JSON requests to that service's `/api/v1/` API ([PAT-001](../patterns/PAT-001-remote-service-client.md)). There is no message broker in the system, and none of the builds depends on one.

A broker would bring asynchronous delivery, retries and fan-out, and with them a new platform to run, new failure modes and a second way for services to depend on each other.

## Decision

Calls between BookStore services are synchronous HTTP requests with JSON bodies to the callee's versioned REST API, and no message broker is used between them; introducing one needs a new ADR.

Calls to systems outside BookStore, such as the bank check dynapay sends to an AWS Lambda function, are outside this decision.

## Consequences

- One integration style to build, test, secure and observe; every call appears in a distributed trace as a request and its response.
- A caller waits for its callee: a slow or failing service slows or fails its callers unless they limit the wait and degrade.
- Work that must reach another service even when it is down needs its own recovery, such as a retry or a periodic reconciliation, designed by the team that owns it.
- New client code uses RestClient ([ADR-0005](ADR-0005-restclient-for-new-service-clients.md)).

## Glossary terms

None.
