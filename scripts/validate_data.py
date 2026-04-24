#!/usr/bin/env python3
"""Validate JSONL data files for the theory archive."""

from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA_FILES = [ROOT / "data" / "clues.jsonl", ROOT / "data" / "theories.jsonl"]


def validate_jsonl(path: Path) -> int:
    errors = 0
    seen_ids: set[str] = set()

    for line_number, raw_line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = raw_line.strip()
        if not line:
            continue

        try:
            item = json.loads(line)
        except json.JSONDecodeError as exc:
            print(f"{path}:{line_number}: invalid JSON: {exc}")
            errors += 1
            continue

        item_id = item.get("id")
        if not isinstance(item_id, str) or not item_id:
            print(f"{path}:{line_number}: missing string id")
            errors += 1
            continue

        if item_id in seen_ids:
            print(f"{path}:{line_number}: duplicate id {item_id}")
            errors += 1
        seen_ids.add(item_id)

    return errors


def main() -> int:
    errors = 0
    for path in DATA_FILES:
        if not path.exists():
            print(f"{path}: missing file")
            errors += 1
            continue
        errors += validate_jsonl(path)

    if errors:
        print(f"Validation failed with {errors} error(s).")
        return 1

    print("All JSONL data files are valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

