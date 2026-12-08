---
id: STD-DEPLOY-001
title: Kubernetes deployment
status: active
tags: ["bookstore:books", "bookstore:clients", "bookstore:carts", "bookstore:storage", "bookstore:orders", "bookstore:ratings", "bookstore:payments", "bookstore:dynapay", "bookstore:ingest", "bookstore:web", "Kubernetes", "ingress-nginx", "Docker", "GitHub Container Registry", "deployment"]
---
## Rule

Every BookStore service deploys to the `bookstore` namespace, listens on container port 8080 (the web store on 4200), is exposed by a Kubernetes service on a port of its own, and is reached from outside through the ingress path `/api/<service>/`.

## Rationale

Fixed conventions let one set of scripts build, deploy and wire every service, and let the web store and the load generator find any service by its name alone.

## How to comply

- Service ports are allocated one per service: clients 81, books 82, carts 83, storage 84, orders 85, payments 86, dynapay 87, ratings 88, ingest 89, web 90. A new service takes the next free port.
- Add an ingress rule `/api/<service>/?(.*)` to `k8s/ingress.yaml`; the web store is served at `/`.
- Publish the service's images to `ghcr.io/ihudak` as `<service>-agents` (with the observability agents, [STD-OBS-001](STD-OBS-001-observability.md)) and `<service>-noagent`.
- Give the deployment the probes [STD-OPS-001](STD-OPS-001-health-and-probes.md) requires and the configuration [STD-OPS-002](STD-OPS-002-service-configuration.md) requires.
