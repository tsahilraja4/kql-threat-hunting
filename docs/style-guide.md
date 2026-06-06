# KQL Style Guide

## Metadata

Every query starts with searchable `// Field: value` metadata. Required fields are enforced by `scripts/lint_kql.py`.

The `ID` value must match the filename stem. The `Domain` value must match the domain folder.

## Commenting

Use section banners:

```kql
// --- Parameters ---
// --- Baseline ---
// --- Detection window ---
// --- Correlation ---
// --- Analyst-ready output ---
```

Explain why a join type is used, why dynamic fields are expanded, and which tuning knobs are expected to vary by tenant.

## Performance

- Push `where` filters early.
- Project only the columns required by later stages.
- Use `materialize()` only when a filtered subquery is reused.
- Prefer `has` and `has_any` for indexed whole-term search.
- Use `contains` only for short switches, fragments, or true substring matching.

## Portability

Canonical queries should run without private tenant functions. If a parser or custom function is required, version it in this repository and document the dependency in the query header.

## Hunting and Detection Differences

Hunting content can rely on UI-provided time ranges when appropriate. Scheduled detection seeds should declare windows as parameters so lookback, schedule, and suppression can be mapped into rule wrappers later.
