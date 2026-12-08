# bookstore-arch

BookStore's organisation architecture: the decisions, standards, principles and patterns that bind every BookStore service, and the technology radar new work chooses from. The code is in [ihudak/bookstore](https://github.com/ihudak/bookstore); the teams' requirements, specifications, designs and team-level decisions are in [ihudak/bookstore-specs](https://github.com/ihudak/bookstore-specs).

## Layout

| Path | What it holds |
|---|---|
| `index.yaml` | The catalog: one entry per artifact, with its id, type, title, status, path and tags |
| `radar.yaml` | The technology radar: each technology's ring (adopt, trial, assess, hold, retire) |
| `decisions/` | ADRs, listed in [decisions/README.md](decisions/README.md) |
| `standards/` | Binding rules (`STD-…`) |
| `principles/` | Preferences that guide choices (`PRN-…`) |
| `patterns/` | Proven ways to build recurring parts (`PAT-…`) |
| `reference-architectures/` | How the system fits together (`RA-…`) |
| `templates/` | The ADR template |
| `tests/` | Decision tests: the catalog, the files and the ADR table agree |
| [GLOSSARY.md](GLOSSARY.md) | The terms these documents use |

Every artifact opens with its rule, in one sentence: under `## Decision` in an ADR, under `## Rule` everywhere else.

## How Shipwright uses this repository

[Shipwright](https://github.com/ihudak/shipwright)'s commands check new work against it. Point `ARCHITECTURE_REPO_PATH` at a clone:

```
export ARCHITECTURE_REPO_PATH=~/dev/demo/bookstore-arch
```

- **Grounding.** `/product-workflows:create-ard`, `/product-workflows:specify`, `/product-workflows:update-spec` and `/dev-workflows:design` read the catalog, the radar and the accepted ADRs and active standards. They cite what binds the work and raise what it contradicts, such as a technology on hold or a standard a new endpoint breaks. They only read this repository; it is mounted read-only in the AI sandbox.
- **Team decisions.** Each team's own decisions live in its ARDs in `bookstore-specs`. `/product-workflows:harvest-decisions` collects them into `bookstore-specs/architecture/`, which grounding reads beside this repository.
- **Promotion.** `/product-workflows:promote-decisions` compares those team decisions with this repository and proposes the ones worth adopting everywhere as new ADRs, by pull request. It writes here, so run it in a session started inside this repository, not in the sandbox, where the repository is read-only.

## Changing anything

Through a pull request, reviewed by the code owners: see [CONTRIBUTING.md](CONTRIBUTING.md). The decision tests run in CI and locally with:

```
uv run --no-project --no-build --quiet --with pytest --with pyyaml python -m pytest -q tests
```
