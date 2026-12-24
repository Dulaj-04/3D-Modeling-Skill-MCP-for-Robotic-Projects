"""The user's own bought parts, with where each size came from.

Stored as one JSON file on the user's computer:
ROBOT_DESIGN_HOME, or ~/.robot-design-mcp when that is not set.
"""

from __future__ import annotations

import datetime
import json
import os
from pathlib import Path


def store() -> Path:
    return Path(os.environ.get("ROBOT_DESIGN_HOME") or Path.home() / ".robot-design-mcp") / "parts.json"


def load() -> dict[str, dict]:
    p = store()
    if not p.exists():
        return {}
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise ValueError(f"{p} is damaged ({e}). Fix or move it first; it was not changed.") from e
    if not isinstance(data, dict):
        raise ValueError(f"{p} does not hold a parts list. It was not changed.")
    return data


def status(part: dict) -> str:
    if part["confirmed_by_user"]:
        return "confirmed"
    return "NOT confirmed: show the sizes to the user before using them"


def listed(search: str = "") -> dict:
    parts = load()
    s = search.lower().strip()
    hits = {n: dict(p, status=status(p)) for n, p in parts.items() if s in n.lower() or s in p["exact_type"].lower()}
    return dict(stored_in=str(store()), count=len(hits), parts=hits)


def save(name: str, exact_type: str, sizes_mm: dict[str, float], source: str, confirmed_by_user: bool,
         checked_against_photo: bool = False, notes: str = "") -> dict:
    if not name.strip() or not exact_type.strip():
        raise ValueError("Give the part a name and its exact type, such as brand, model and version.")
    if not sizes_mm:
        raise ValueError("Give at least one size in mm.")
    if bad := [k for k, v in sizes_mm.items() if v <= 0]:
        raise ValueError(f"These sizes are not above zero: {', '.join(bad)}.")
    if not source.strip():
        raise ValueError("Say where the sizes come from: a datasheet link, or 'measured with calipers'.")
    parts = load()
    old = parts.get(name)
    parts[name] = dict(exact_type=exact_type, sizes_mm=sizes_mm, source=source, confirmed_by_user=confirmed_by_user,
                       checked_against_photo=checked_against_photo, notes=notes,
                       saved=datetime.date.today().isoformat())
    p = store()
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(".tmp")
    tmp.write_text(json.dumps(parts, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(p)
    result = dict(saved=name, status=status(parts[name]), stored_in=str(p))
    if old:
        result["replaced"] = old
    return result
