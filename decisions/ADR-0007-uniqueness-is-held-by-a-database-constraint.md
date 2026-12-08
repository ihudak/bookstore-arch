---
id: ADR-0007
title: Uniqueness is held by a database constraint
status: accepted
date: 2026-12-08
deciders: ["BookStore architecture group"]
tags: ["bookstore:ratings", "PostgreSQL", "database", "data integrity"]
---
## Context

Origin: team decisions BOOK-2-01-AD3 — bookstore-specs

Nothing in bookstore:ratings held one rating per customer e-mail and ISBN: the `ratings` table had no unique constraint, and a repeated add inserted a second row. A lookup by e-mail and ISBN before insert does not close that gap by itself, because two concurrent adds can both find nothing and both insert. The requirement this serves has an add for a pair that already holds a rating change that rating rather than be refused. One team decided it: the record is applied in one design, no other folder cites it, and no other folder departs from it.

## Decision

The `ratings` table carries a unique constraint on (`email`, `isbn`), compared as the ratings database compares text, ignoring letter case (Stack & invariants), and two adds for one pair, concurrent or not, leave exactly one rating: an add for a pair that already holds a rating is applied to it as a change, as [AD#4] states. The constraint is the guarantee, and no write path relies on a lookup alone.

Scope: bookstore:ratings' `ratings` table and its create path. In the rule, "(Stack & invariants)" and "[AD#4]" name parts of the record's source ARD: the section recording that the ratings database compares text ignoring letter case, and the decision that applies a repeat add to the existing rating as a change.

## Consequences

- Positive: one customer e-mail and ISBN cannot hold a second rating, whether the second add is a repeat or races the first; the database refuses the duplicate even when two lookups both find nothing.
- Positive: a repeat add changes the existing rating instead of being refused as a conflict.
- Negative: every create path has to handle the constraint. A create that loses the race on it must still be applied as a change, and the source ARD leaves how to do that to the design.
- Negative: the e-mail in the pair is compared ignoring letter case, as the ratings database compares text, so two e-mails that differ only in capitals share one rating. A case-sensitive collation on `ratings.email` was rejected: `ddl-auto=update` does not change an existing column's collation, so it would need a schema change by hand in every environment, for a case no acceptance criterion requires.
- Negative: under `ddl-auto=update` the constraint cannot be added over duplicate pairs already in the table, and the service starts without it. The table has to be free of duplicates when the constraint is created, and the constraint has to be confirmed present before the rule is relied on.

Follow-ups:

- Team record BOOK-2-01-AD3 stays as it is. `/product-workflows:promote-decisions` records the outcome on it.

## Glossary terms

None.
