#!/usr/bin/env python3
"""Validate generated detection manifests against source query metadata."""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

import generate_index


REPO_ROOT = Path(__file__).resolve().parents[1]
JSON_PATH = REPO_ROOT / "manifests" / "detections.json"
CSV_PATH = REPO_ROOT / "manifests" / "detections.csv"
REQUIRED_KEYS = set(generate_index.FIELD_ORDER)


def fail(message: str) -> int:
    print(f"Manifest validation failed: {message}", file=sys.stderr)
    return 1


def main() -> int:
    if not JSON_PATH.exists():
        return fail("manifests/detections.json is missing")
    if not CSV_PATH.exists():
        return fail("manifests/detections.csv is missing")

    expected_records = generate_index.build_manifest()
    actual_json = json.loads(JSON_PATH.read_text(encoding="utf-8"))
    with CSV_PATH.open(newline="", encoding="utf-8") as handle:
        actual_csv = list(csv.DictReader(handle))

    if actual_json != expected_records:
        return fail("detections.json is stale or does not match query headers")

    normalized_expected_csv = [
        {field: record.get(field, "") for field in generate_index.FIELD_ORDER}
        for record in expected_records
    ]
    if actual_csv != normalized_expected_csv:
        return fail("detections.csv is stale or does not match query headers")

    ids = [record["id"] for record in actual_json]
    if len(ids) != len(set(ids)):
        return fail("duplicate detection IDs found")

    for record in actual_json:
        missing = sorted(key for key in REQUIRED_KEYS if not record.get(key))
        if missing:
            return fail(f"{record.get('path', '<unknown>')} is missing {', '.join(missing)}")
        query_path = REPO_ROOT / record["path"]
        if not query_path.exists():
            return fail(f"{record['path']} does not exist")

    print(f"Manifest validation passed for {len(actual_json)} detections.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
