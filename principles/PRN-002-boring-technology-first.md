---
id: PRN-002
title: Boring technology first
status: active
tags: ["technology choice", "radar"]
---
## Rule

We prefer what the radar's `adopt` ring holds; a technology outside it needs an ADR before it reaches production.

## Rationale

Every technology BookStore runs must be built with, operated, upgraded and secured, by people who know it. Well-understood tools leave that effort for the product. A new technology can still earn its place, but through a decision everyone can see, not one buried in a single service.

## In practice

- The radar is in [radar.yaml](../radar.yaml); its rings are explained in [GLOSSARY.md](../GLOSSARY.md).
- `trial` and `assess` entries may be used where their description says; anything on `hold` or `retire` is not used for new work.
