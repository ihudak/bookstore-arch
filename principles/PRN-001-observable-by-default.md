---
id: PRN-001
title: Observable by default
status: active
tags: ["observability", "operations", "Dynatrace OneAgent", "OpenTelemetry"]
---
## Rule

We prefer services that can be observed without code changes: health endpoints, logs that say what happened, and running under either observability agent.

## Rationale

A problem in production is found by observing the system, not by redeploying it with more logging. A service that is observable from its first release costs less to run than one made observable after its first incident.

## In practice

- [STD-OPS-001](../standards/STD-OPS-001-health-and-probes.md) and [STD-OBS-001](../standards/STD-OBS-001-observability.md) are the binding parts of this principle.
- A design says how its new behaviour will show up in traces and logs.
