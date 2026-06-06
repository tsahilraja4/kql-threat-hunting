#!/usr/bin/env python3
"""Generate query discovery manifests from KQL metadata headers."""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from io import StringIO
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
QUERY_ROOT = REPO_ROOT / "queries"
MANIFEST_ROOT = REPO_ROOT / "manifests"
JSON_PATH = MANIFEST_ROOT / "detections.json"
CSV_PATH = MANIFEST_ROOT / "detections.csv"
HEADER_RE = re.compile(r"^//\s*([^:]+):\s*(.*)$")
FIELD_ORDER = [
    "id",
    "title",
    "status",
    "platform",
    "domain",
    "tables",
    "mitre",
    "detection_intent",
    "analyst_question",
    "false_positives",
    "tuning_knobs",
    "entity_outputs",
    "validation_status",
    "usage_note",
    "path",
]
HEADER_TO_KEY = {
    "Title": "title",
    "ID": "id",
    "Status": "status",
    "Platform": "platform",
    "Domain": "domain",
    "Tables": "tables",
    "MITRE": "mitre",
    "Detection intent": "detection_intent",
    "Analyst question": "analyst_question",
    "False positives": "false_positives",
    "Tuning knobs": "tuning_knobs",
    "Entity outputs": "entity_outputs",
    "Validation status": "validation_status",
    "Usage note": "usage_note",
}


def canonical_query_paths() -> list[Path]:
    return sorted(
        path
        for path in QUERY_ROOT.rglob("*.kql")
        if "_templates" not in path.parts
    )


def parse_header(path: Path) -> dict[str, str]:
    metadata: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("//"):
            break
        match = HEADER_RE.match(line)
        if not match:
            continue
        key = HEADER_TO_KEY.get(match.group(1).strip())
        if key:
            metadata[key] = match.group(2).strip()
    metadata["path"] = path.relative_to(REPO_ROOT).as_posix()
    return metadata


def build_manifest() -> list[dict[str, str]]:
    records = [parse_header(path) for path in canonical_query_paths()]
    return sorted(records, key=lambda item: (item.get("domain", ""), item.get("id", "")))


def render_json(records: list[dict[str, str]]) -> str:
    return json.dumps(records, indent=2, sort_keys=False) + "\n"


def render_csv(records: list[dict[str, str]]) -> str:
    buffer = StringIO()
    writer = csv.DictWriter(buffer, fieldnames=FIELD_ORDER, lineterminator="\n")
    writer.writeheader()
    for record in records:
        writer.writerow({field: record.get(field, "") for field in FIELD_ORDER})
    return buffer.getvalue()


def write_manifest(records: list[dict[str, str]]) -> None:
    MANIFEST_ROOT.mkdir(parents=True, exist_ok=True)
    JSON_PATH.write_text(render_json(records), encoding="utf-8")
    CSV_PATH.write_text(render_csv(records), encoding="utf-8")


def check_manifest(records: list[dict[str, str]]) -> int:
    expected = {
        JSON_PATH: render_json(records),
        CSV_PATH: render_csv(records),
    }
    missing_or_stale = []
    for path, expected_text in expected.items():
        if not path.exists() or path.read_text(encoding="utf-8") != expected_text:
            missing_or_stale.append(path.relative_to(REPO_ROOT))

    if missing_or_stale:
        print("Manifest check failed. Regenerate with: python scripts/generate_index.py")
        for path in missing_or_stale:
            print(f"- {path}")
        return 1

    print("Manifest check passed.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="fail if generated manifests are stale")
    args = parser.parse_args()
    records = build_manifest()

    if args.check:
        return check_manifest(records)

    write_manifest(records)
    print(f"Wrote {JSON_PATH.relative_to(REPO_ROOT)} and {CSV_PATH.relative_to(REPO_ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
