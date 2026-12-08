"""Decision tests: the catalog, the artifact files and the ADR table agree.

Run from the repository root:

    uv run --no-project --no-build --quiet --with pytest --with pyyaml python -m pytest -q tests
"""
import datetime
import re
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parent.parent
DECISIONS = ROOT / "decisions"
CATALOG = ROOT / "index.yaml"
TEMPLATE = ROOT / "templates" / "ADR-template.md"

ID_RE = re.compile(r"^[A-Z][A-Z0-9]*(-[A-Z0-9]+)+$")
TITLE_RE = re.compile(r"^[A-Za-z0-9 ,.()/-]+$")
FOLDER_BY_TYPE = {
    "decision": "decisions",
    "standard": "standards",
    "principle": "principles",
    "pattern": "patterns",
    "reference-architecture": "reference-architectures",
}
STATUS_BY_TYPE = {
    "decision": {"proposed", "accepted", "superseded", "deprecated", "rejected"},
    **{t: {"active", "proposed", "deprecated", "superseded"}
       for t in ("standard", "principle", "pattern", "reference-architecture")},
}
REQUIRED_ENTRY_KEYS = ("id", "type", "title", "status", "path", "tags")
ADR_KEYS = ("id", "title", "status", "date", "deciders", "tags")
ADR_HEADINGS = ("## Context", "## Decision", "## Consequences", "## Glossary terms")
ROW_RE = re.compile(
    r"^\|\s*\[([^\]]+)\]\(([^)]+)\)\s*\|\s*(.+?)\s*\|\s*([a-z]+)\s*\|\s*(\d{4}-\d{2}-\d{2})\s*\|\s*$"
)
NOT_ARTIFACTS = {"README.md", "index.md"}


def load_catalog():
    data = yaml.safe_load(CATALOG.read_text(encoding="utf-8"))
    assert isinstance(data, dict) and isinstance(data.get("artifacts"), list), \
        "index.yaml must hold an 'artifacts' list"
    return data["artifacts"] or []


def split_frontmatter(path):
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not match:
        pytest.fail(f"{path.relative_to(ROOT)}: no '---' frontmatter block")
    try:
        meta = yaml.safe_load(match.group(1))
    except yaml.YAMLError as exc:
        pytest.fail(f"{path.relative_to(ROOT)}: frontmatter does not parse: {exc}")
    if not isinstance(meta, dict):
        pytest.fail(f"{path.relative_to(ROOT)}: frontmatter is not a mapping")
    return meta, match.group(2)


def artifact_files():
    found = set()
    for folder in FOLDER_BY_TYPE.values():
        base = ROOT / folder
        if base.is_dir():
            found |= {p.relative_to(ROOT).as_posix() for p in base.rglob("*.md")
                      if p.name not in NOT_ARTIFACTS}
    return found


def adr_rows():
    """(id, file, title, status, date) for every row of the ADR table in decisions/README.md."""
    table = DECISIONS / "README.md"
    return [m.groups() for m in map(ROW_RE.match, table.read_text(encoding="utf-8").splitlines()) if m]


def headings(body):
    return [line.strip() for line in body.splitlines() if line.startswith("## ")]


def section(body, heading):
    match = re.search(rf"^{re.escape(heading)}\s*\n(.*?)(?=^## |\Z)", body, re.S | re.M)
    return match.group(1).strip() if match else ""


def test_catalog_entries_have_required_fields():
    for entry in load_catalog():
        missing = [k for k in REQUIRED_ENTRY_KEYS if k not in entry]
        assert not missing, f"{entry.get('id')}: missing {missing}"
        assert isinstance(entry["tags"], list) and all(isinstance(t, str) for t in entry["tags"]), \
            f"{entry['id']}: tags must be a list of strings"


def test_catalog_ids_match_grammar_and_are_unique():
    ids = [e.get("id") for e in load_catalog()]
    for artifact_id in ids:
        assert isinstance(artifact_id, str) and ID_RE.match(artifact_id), f"bad id: {artifact_id!r}"
    duplicates = sorted({i for i in ids if ids.count(i) > 1})
    assert not duplicates, f"duplicate ids: {duplicates}"


def test_catalog_type_status_and_folder():
    for entry in load_catalog():
        kind = entry.get("type")
        assert kind in FOLDER_BY_TYPE, f"{entry.get('id')}: unknown type {kind!r}"
        assert entry.get("status") in STATUS_BY_TYPE[kind], \
            f"{entry['id']}: status {entry.get('status')!r} not allowed for {kind}"
        assert str(entry.get("path")).startswith(FOLDER_BY_TYPE[kind] + "/"), \
            f"{entry['id']}: a {kind} belongs under {FOLDER_BY_TYPE[kind]}/"


def test_catalog_and_files_match():
    catalogued = {e.get("path") for e in load_catalog()}
    on_disk = artifact_files()
    assert not catalogued - on_disk, f"catalogued but missing: {sorted(catalogued - on_disk)}"
    assert not on_disk - catalogued, f"files not in index.yaml: {sorted(on_disk - catalogued)}"


def test_frontmatter_matches_catalog():
    for entry in load_catalog():
        path = ROOT / entry["path"]
        if not path.is_file():
            continue  # reported by test_catalog_and_files_match
        meta, _ = split_frontmatter(path)
        for key in ("id", "title", "status"):
            assert meta.get(key) == entry[key], \
                f"{entry['path']}: frontmatter {key} {meta.get(key)!r} != catalog {entry[key]!r}"
        assert path.stem.startswith(entry["id"] + "-"), f"{entry['path']}: file name must start with '{entry['id']}-'"
        assert TITLE_RE.match(str(entry["title"])), f"{entry['id']}: title {entry['title']!r} has unsafe characters"


def test_adrs_follow_template():
    for path in sorted(DECISIONS.glob("*.md")):
        if path.name in NOT_ARTIFACTS:
            continue
        meta, body = split_frontmatter(path)
        missing = [k for k in ADR_KEYS if k not in meta]
        assert not missing, f"{path.name}: frontmatter missing {missing}"
        found = [h for h in headings(body) if h in ADR_HEADINGS]
        assert found == list(ADR_HEADINGS), f"{path.name}: headings {found}, expected {list(ADR_HEADINGS)}"
        assert section(body, "## Decision"), f"{path.name}: empty Decision"
        assert isinstance(meta["date"], datetime.date), f"{path.name}: date {meta['date']!r} is not YYYY-MM-DD"


def test_rule_section_first_sentence():
    for folder in ("standards", "principles", "patterns"):
        for path in sorted((ROOT / folder).glob("*.md")) if (ROOT / folder).is_dir() else []:
            if path.name in NOT_ARTIFACTS:
                continue
            _, body = split_frontmatter(path)
            assert section(body, "## Rule"), f"{folder}/{path.name}: needs a non-empty '## Rule' section"


def test_adr_table_lists_every_adr():
    files = {}
    for path in DECISIONS.glob("*.md"):
        if path.name not in NOT_ARTIFACTS:
            files[path.name] = split_frontmatter(path)[0]
    rows = adr_rows()
    assert {(i, f) for i, f, *_ in rows} == {(m.get("id"), name) for name, m in files.items()}, \
        "decisions/README.md must have exactly one row per ADR: | [ID](file) | Title | status | date |"
    assert len(rows) == len(files), "decisions/README.md lists an ADR more than once"
    for _, name, title, status, date in rows:
        meta = files[name]
        assert meta.get("title") == title, f"{name}: table title {title!r}, frontmatter {meta.get('title')!r}"
        assert meta.get("status") == status, f"{name}: table says {status!r}, frontmatter says {meta.get('status')!r}"
        assert str(meta.get("date")) == date, f"{name}: table date {date}, frontmatter {meta.get('date')}"


def test_template_shape():
    meta, body = split_frontmatter(TEMPLATE)
    missing = [k for k in ADR_KEYS if k not in meta]
    assert not missing, f"template frontmatter missing {missing}"
    assert meta["status"] == "proposed"
    assert [h for h in headings(body) if h in ADR_HEADINGS] == list(ADR_HEADINGS)
