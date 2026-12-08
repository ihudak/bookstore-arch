# Contributing

Everything in this repository changes through a pull request, reviewed by the code owners (`CODEOWNERS`). Nothing is committed straight to `main`.

## Proposing an ADR

1. Copy `templates/ADR-template.md` to `decisions/ADR-NNNN-<slug>.md`, with the next free number, zero-padded to four digits.
2. Fill in its frontmatter (`status: proposed`, today's date) and its four sections. The Decision opens with the rule, in one sentence.
3. Append its entry to the end of `index.yaml`, shaped like the other decision entries.
4. Append its row to the table in `decisions/README.md`: `| [ADR-NNNN](ADR-NNNN-<slug>.md) | <title> | proposed | <date> |`.
5. Add any new term to `GLOSSARY.md`.

An ADR becomes `accepted` when its pull request is approved and merged with the status changed in all three places. Shipwright's `/product-workflows:promote-decisions` proposes ADRs this way, from the team decisions harvested in `bookstore-specs`; its pull requests are reviewed like any other.

Titles use only letters, digits, spaces and `- , . ( ) /`.

## Standards, principles, patterns and the radar

A new or changed standard, principle or pattern carries `## Rule` first, its rule in one sentence, and an entry in `index.yaml`. A radar entry put on hold or retired names its replacement.

## Commit messages

[Conventional Commits](https://www.conventionalcommits.org/): `docs(adr): propose ADR-0006 …`, `docs(std): …`, `docs(radar): …`, `chore: …`.

## Decision tests

The tests under `tests/` check that the catalog, the files and the ADR table agree. Run them from the repository root with:

```
uv run --no-project --no-build --quiet --with pytest --with pyyaml python -m pytest -q tests
```

They need `pytest` and `pyyaml` (the package that provides the `yaml` module). CI runs them on every pull request.
