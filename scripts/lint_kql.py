#!/usr/bin/env python3
"""Static lint checks for canonical KQL query files."""

from __future__ import annotations

import re
import sys
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
QUERY_ROOT = REPO_ROOT / "queries"
VALID_DOMAINS = {"identity", "admin", "endpoint", "network", "email"}
VALID_STATUSES = {"experimental", "tuned", "production"}
VALID_PLATFORMS = {"Microsoft Sentinel", "Microsoft Defender XDR", "Both"}
REQUIRED_METADATA = [
    "Title",
    "ID",
    "Status",
    "Platform",
    "Domain",
    "Tables",
    "MITRE",
    "Detection intent",
    "Analyst question",
    "False positives",
    "Tuning knobs",
    "Entity outputs",
    "Validation status",
    "Usage note",
]
REQUIRED_SECTIONS = ["Parameters", "Analyst-ready output"]
KEBAB_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*\.kql$")
HEADER_RE = re.compile(r"^//\s*([^:]+):\s*(.*)$")
SECTION_RE = re.compile(r"^//\s*---\s*(.*?)\s*---\s*$")


def canonical_query_paths() -> list[Path]:
    return sorted(
        path
        for path in QUERY_ROOT.rglob("*.kql")
        if "_templates" not in path.parts
    )


def parse_metadata(lines: list[str]) -> dict[str, str]:
    metadata: dict[str, str] = {}
    for line in lines:
        if not line.startswith("//"):
            break
        match = HEADER_RE.match(line.rstrip())
        if match:
            metadata[match.group(1).strip()] = match.group(2).strip()
    return metadata


def parse_sections(lines: list[str]) -> set[str]:
    sections: set[str] = set()
    for line in lines:
        match = SECTION_RE.match(line.rstrip())
        if match:
            sections.add(match.group(1).strip())
    return sections


def lint_let_statements(path: Path, lines: list[str]) -> list[str]:
    errors: list[str] = []
    statement_start = None
    statement_lines: list[str] = []

    def finish_statement(end_line: int) -> None:
        nonlocal statement_start, statement_lines
        if statement_start is None:
            return
        joined = "\n".join(statement_lines).strip()
        if not joined.endswith(";"):
            errors.append(
                f"{path}: let statement starting on line {statement_start} must end with a semicolon"
            )
        for offset, statement_line in enumerate(statement_lines, start=statement_start):
            if not statement_line.strip():
                errors.append(
                    f"{path}: blank line inside let statement starting on line {statement_start} at line {offset}"
                )
        statement_start = None
        statement_lines = []

    for line_number, line in enumerate(lines, start=1):
        stripped = line.strip()
        if statement_start is None:
            if stripped.startswith("let "):
                statement_start = line_number
                statement_lines = [line.rstrip("\n")]
                if stripped.endswith(";"):
                    finish_statement(line_number)
            continue

        statement_lines.append(line.rstrip("\n"))
        if stripped.endswith(";"):
            finish_statement(line_number)

    finish_statement(len(lines))
    return errors


def lint_query(path: Path) -> list[str]:
    rel = path.relative_to(REPO_ROOT)
    errors: list[str] = []
    lines = path.read_text(encoding="utf-8").splitlines()
    metadata = parse_metadata(lines)
    sections = parse_sections(lines)

    if not KEBAB_RE.match(path.name):
        errors.append(f"{rel}: filename must be lowercase kebab-case")

    domain = path.relative_to(QUERY_ROOT).parts[0]
    if domain not in VALID_DOMAINS:
        errors.append(f"{rel}: query must live under one of {sorted(VALID_DOMAINS)}")

    for field in REQUIRED_METADATA:
        if not metadata.get(field):
            errors.append(f"{rel}: missing metadata field '{field}'")

    if metadata.get("ID") and metadata["ID"] != path.stem:
        errors.append(f"{rel}: metadata ID must match filename stem '{path.stem}'")

    if metadata.get("Domain") and metadata["Domain"] != domain:
        errors.append(f"{rel}: metadata Domain must match folder '{domain}'")

    if metadata.get("Status") and metadata["Status"] not in VALID_STATUSES:
        errors.append(f"{rel}: Status must be one of {sorted(VALID_STATUSES)}")

    if metadata.get("Platform") and metadata["Platform"] not in VALID_PLATFORMS:
        errors.append(f"{rel}: Platform must be one of {sorted(VALID_PLATFORMS)}")

    for section in REQUIRED_SECTIONS:
        if section not in sections:
            errors.append(f"{rel}: missing section banner '// --- {section} ---'")

    text = "\n".join(lines)
    if "contains" in text and "has_any" not in text and " has " not in text:
        errors.append(f"{rel}: contains is used without any indexed has/has_any alternative")

    if "join kind=" in text and not re.search(r"//.*join|//.*leftanti|//.*inner|//.*leftouter", text):
        errors.append(f"{rel}: joins must have a nearby comment explaining semantics")

    if "mv-expand" in text and not re.search(r"//.*mv-expand|//.*dynamic", text):
        errors.append(f"{rel}: mv-expand must be explained in a comment")

    errors.extend(lint_let_statements(rel, lines))
    return errors


def main() -> int:
    paths = canonical_query_paths()
    if not paths:
        print("No canonical query files found.", file=sys.stderr)
        return 1

    errors = []
    for path in paths:
        errors.extend(lint_query(path))

    if errors:
        print("KQL lint failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"KQL lint passed for {len(paths)} query files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
