"""Radar tests: every entry is well formed, and what is on hold or retired names its replacement."""
from pathlib import Path

import yaml

RADAR = Path(__file__).resolve().parent.parent / "radar.yaml"
QUADRANTS = {"languages-and-frameworks", "platforms", "tools", "techniques"}
RINGS = {"adopt", "trial", "assess", "hold", "retire"}


def entries():
    data = yaml.safe_load(RADAR.read_text(encoding="utf-8"))
    assert isinstance(data, dict) and isinstance(data.get("entries"), list), \
        "radar.yaml must hold an 'entries' list"
    return data["entries"] or []


def test_radar_entries_well_formed():
    for entry in entries():
        name = entry.get("name")
        assert isinstance(name, str) and name.strip(), f"entry without a name: {entry}"
        assert entry.get("quadrant") in QUADRANTS, f"{name}: quadrant {entry.get('quadrant')!r}"
        assert entry.get("ring") in RINGS, f"{name}: ring {entry.get('ring')!r}"
        assert str(entry.get("description") or "").strip(), f"{name}: empty description"


def test_radar_names_unique():
    names = [str(e.get("name")).casefold() for e in entries()]
    duplicates = sorted({n for n in names if names.count(n) > 1})
    assert not duplicates, f"duplicate radar names: {duplicates}"


def test_hold_and_retire_name_a_replacement():
    by_name = {e.get("name"): e for e in entries()}
    for entry in entries():
        if entry.get("ring") in ("hold", "retire"):
            replacement = by_name.get(entry.get("replacement"))
            assert replacement is not None and replacement is not entry, \
                f"{entry['name']}: 'replacement' must name another radar entry"
            assert replacement.get("ring") in ("adopt", "trial"), \
                f"{entry['name']}: replacement {replacement['name']} must be in adopt or trial"
