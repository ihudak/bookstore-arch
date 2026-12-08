---
id: ADR-0004
title: PostgreSQL for new databases
status: accepted
date: 2026-12-08
deciders: ["BookStore architecture group"]
tags: ["PostgreSQL", "MySQL", "database", "data ownership"]
---
## Context

BookStore runs two relational database servers. `books`, `storage`, `orders` and `ingest` keep their databases on PostgreSQL; `clients`, `carts`, `ratings`, `payments` and `dynapay` keep theirs on MySQL. Running two engines doubles the backups, upgrades, tuning and expertise the platform needs, for no capability that one of them lacks.

## Decision

A new BookStore service keeps its database in PostgreSQL; existing MySQL databases are not migrated by this decision.

A service that moves off MySQL later does so through its own change, planned by the team that owns it.

## Consequences

- New services add no load to the MySQL server, which shrinks over time instead of growing.
- Teams working on a MySQL-backed service keep MySQL for that service; the radar puts MySQL on hold for new work only.
- Until the last MySQL database moves, the platform still runs both engines.

## Glossary terms

None.
