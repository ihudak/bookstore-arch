---
id: STD-OBS-001
title: Observability
status: active
tags: ["bookstore:books", "bookstore:clients", "bookstore:carts", "bookstore:storage", "bookstore:orders", "bookstore:ratings", "bookstore:payments", "bookstore:dynapay", "bookstore:ingest", "Dynatrace OneAgent", "OpenTelemetry", "observability"]
---
## Rule

Every BookStore backend service can run with Dynatrace OneAgent or with an OpenTelemetry agent, chosen per service by its `<service>_agent` entry (`oneAgent`, `otelAgent` or `none`) in `bookstore-agents-configmap`, without a code change.

## Rationale

Traces, metrics and logs are how BookStore finds out what is slow or failing in production. Choosing the agent in configuration rather than in code means a service is never rebuilt to change how it is observed, and either agent sees the same requests.

## How to comply

- Build the service's `-agents` image from the base images in `agents/`, which carry both agents and start the one the `AGENT` setting names.
- Add the service's `<service>_agent` entry to `k8s/config_agents.yaml`.
- Add no agent-specific code or dependency to the service itself.
