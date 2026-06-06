# KQL Threat Hunting

Deeply documented KQL detection queries for profile-centric investigations across Microsoft Sentinel and Microsoft Defender XDR.

This repository keeps raw `.kql` files as the source of truth, organized by telemetry domain (`identity`, `admin`, `endpoint`, `network`, `email`), with optional Sentinel deployment wrappers in `sentinel/`.

## When to Use This Repo

Use this repository when an investigation starts from a profile, such as a user principal name, mailbox, host owner, source IP, or related account entity, and the first job is to ask focused questions across Microsoft security telemetry.

Use the raw queries in `queries/` for hunting, triage, and detection prototyping. Use `sentinel/` only when the query is being wrapped for deployment as Sentinel analytics or hunting content.

## Supported Data Sources

- `SigninLogs`
- `AuditLogs`
- `OfficeActivity`
- `DeviceProcessEvents`
- `DeviceNetworkEvents`
- `EmailEvents`
- `IdentityLogonEvents`
- `SecurityAlert`
- `SecurityIncident`

## Repository Layout

```text
kql-threat-hunting/
├── queries/
│   ├── identity/
│   ├── admin/
│   ├── endpoint/
│   ├── network/
│   ├── email/
│   └── _templates/
├── docs/
├── scripts/
├── tests/
├── manifests/
└── sentinel/
```

## Quick Start

1. Choose the query matching the first analyst question.
2. Replace the top-level profile parameter, such as `target_upn`.
3. Review the `False positives` and `Tuning knobs` header fields.
4. Run the query in Microsoft Sentinel Logs or Microsoft Defender XDR Advanced Hunting.

Example Sentinel or Log Analytics-backed run:

```bash
az monitor log-analytics query \
  --workspace "$WORKSPACE_ID" \
  --analytics-query "$(cat queries/identity/signin-new-country-after-baseline.kql)"
```

Example Defender XDR run:

1. Open Microsoft Defender XDR.
2. Go to Advanced hunting.
3. Paste a query such as `queries/endpoint/encoded-powershell-for-profile.kql`.
4. Replace the target UPN parameter and run the query.

## Query Conventions

Queries use lowercase kebab-case filenames:

```text
queries/<domain>/<intent>-<signal>-<scope>.kql
```

Every query must have:

- A searchable metadata header.
- A small parameter block near the top.
- `// --- Section ---` comment banners before logical stages.
- Explicit false-positive and tuning notes.
- Narrow, analyst-ready output columns and deterministic sorting.

## Validation

Run local validation before opening a pull request:

```bash
python3 scripts/lint_kql.py
python3 scripts/generate_index.py --check
python3 scripts/validate_manifest.py
```

Regenerate manifests after adding or editing queries:

```bash
python3 scripts/generate_index.py
```

GitHub Actions workflow templates are checked in under `docs/workflows/`. Copy them into `.github/workflows/` when your GitHub token or app installation has permission to write workflow files.

For live Sentinel smoke tests, copy `.env.example` into your local secret store or configure the `WORKSPACE_ID` GitHub Actions secret for a non-production workspace.

## Alternatives

If you only need ad hoc hunting content, use the `.kql` files directly and do not add Sentinel wrappers.

If you need deployable Sentinel rules, keep the canonical query in `queries/` and add deployment metadata under `sentinel/analytic-rules/`.

## Limitations

These queries are portable seeds, not guaranteed tenant-ready detections. Validate table availability, retention, entity mapping, alert schedule, and suppression settings in a non-production environment before promotion.

Defender XDR advanced-hunting examples assume the relevant Defender services are enabled and that baseline windows fit the available raw-data retention window.
