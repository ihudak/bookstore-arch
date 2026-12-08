---
id: ADR-0006
title: Each service enforces its own rules on every write
status: proposed
date: 2026-12-08
deciders: ["BookStore architecture group"]
tags: ["bookstore:ratings", "bookstore:web", "validation", "data integrity"]
---
## Context

Origin: team decisions BOOK-2-01-AD1 — bookstore-specs

Any direct caller of the API bypasses a rule held only by a web form or screen. In BookStore the browser calls each service directly, with no backend for the frontend, and the load generator already calls the ratings API directly. Today bookstore:ratings checks no rule beyond book and client existence when a rating is created, and it checks the star range only in a setter that an omitted value skips. The rating rules must hold however a rating reaches the store, not only through the storefront's forms. One team decided this for bookstore:ratings and for what bookstore:web may rely on: two designs apply it, no other folder cites it, and no departure from it is recorded anywhere else.

## Decision

Buyers only ([AD#2]), one rating per e-mail and ISBN ([AD#3]), whole stars from 1 to 5 and a fixed e-mail and ISBN ([AD#4]), and single-rating removal only ([AD#5]) are each enforced by bookstore:ratings on every write it accepts, whoever sends it; a constraint in bookstore:web — the 1-to-5 input, the read-only e-mail and ISBN, the absent Delete buttons — is a convenience for the customer and is never the only guard of a rule.

Scope: every write path of bookstore:ratings — `POST /api/v1/ratings`, `PUT /api/v1/ratings/{id}`, the `DELETE` endpoints and any write path added later — and what bookstore:web may rely on for a rule. The bracketed references name the source team's own decisions that define each rule, and this ADR does not promote them. The record decides this for bookstore:ratings only, and this ADR states no rule for any other service.

## Consequences

- Positive: no rating rule is held only by a web form or screen, so a direct caller of the ratings API cannot bypass it. That caller may be the load generator or anyone else.
- Positive: the rules hold however a rating reaches the store, as the requirement asks. They do not depend on which client sends the write.
- Positive: bookstore:web can still offer the 1-to-5 input, the read-only e-mail and ISBN and the absent Delete buttons as conveniences, without carrying the guarantee.
- Negative: bookstore:ratings has to enforce every rule on every write path, including any write path added later. Where bookstore:web also constrains an input, the check exists in both places.
- Negative: the rules live in the service and not in front of it. The ingress only rewrites paths, and uniqueness and eligibility need ratings' own data and its call to orders.
- Rejected alternative: enforcing the rules in the web forms only. It fails the requirement that the rules hold however a rating reaches the store, and the load generator already calls the ratings API directly.
- Rejected alternative: enforcing the rules in front of the service, for the reasons above.

Follow-ups:

- The team record BOOK-2-01-AD1 stays as it is. `/product-workflows:promote-decisions` records the outcome of this proposal on it.

## Glossary terms

None.
