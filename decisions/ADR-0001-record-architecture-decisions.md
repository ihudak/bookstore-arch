---
id: ADR-0001
title: Record architecture decisions
status: accepted
date: 2026-12-08
deciders: ["BookStore architecture group"]
tags: ["architecture", "process"]
---
## Context

BookStore is built by several teams, and some decisions bind more than one service: how services talk to each other, where their data lives, which technologies new work may use. Until now those decisions lived in the code and in pull-request discussions, where nobody planning new work could find them.

Each team already records its own decisions in the architecture requirements documents (ARDs) of the `bookstore-specs` repository. What binds every team needs one place of its own.

## Decision

Decisions that bind more than one BookStore service are recorded as ADRs in `decisions/`, numbered in sequence, and change only through a reviewed pull request.

An ADR is never rewritten once accepted: a changed decision is a new ADR that supersedes it. The process is in [CONTRIBUTING.md](../CONTRIBUTING.md).

## Consequences

- New work can be checked against the decisions that bind it before it is designed, not after it is built.
- A team decision that proves useful beyond its team can be proposed here as an ADR; Shipwright's `/product-workflows:promote-decisions` drafts such proposals from the team decisions harvested in `bookstore-specs`.
- Writing an ADR costs a pull request and a review, so only decisions that bind more than one service belong here.

## Glossary terms

- **ADR** (architecture decision record): added to [GLOSSARY.md](../GLOSSARY.md).
