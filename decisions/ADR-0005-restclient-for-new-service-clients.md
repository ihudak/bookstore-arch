---
id: ADR-0005
title: RestClient for new inter-service clients
status: accepted
date: 2026-12-08
deciders: ["BookStore architecture group"]
tags: ["RestClient", "RestTemplate", "Spring Boot", "integration"]
---
## Context

Every call between BookStore services is made with `RestTemplate`. Spring has kept `RestTemplate` in maintenance mode for years and offers `RestClient` in its place: the same synchronous model, with a fluent API, built on the same HTTP infrastructure. BookStore's services run on Spring Boot 3.5, which ships `RestClient`.

Rewriting every existing client at once would touch every service for no change in behaviour.

## Decision

New client code that calls another BookStore service uses Spring's RestClient; an existing RestTemplate client is migrated when its service is next substantially changed, not before.

## Consequences

- New clients use the API Spring develops further, and the number of `RestTemplate` clients only goes down.
- For a while a service may hold clients of both kinds; each client class uses one.
- The client pattern ([PAT-001](../patterns/PAT-001-remote-service-client.md)) stays the same: calls to another service only from client classes, each with its base URL from configuration.

## Glossary terms

None.
