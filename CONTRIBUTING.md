# Contributing

This repository treats raw `.kql` files as the source of truth. Keep each query small, documented, portable, and easy to review.

## Query Rules

- One file answers one first-order analyst question.
- Put metadata first and keep the `ID` equal to the filename without `.kql`.
- Use lowercase kebab-case filenames under the correct domain folder.
- Keep tunable values in the `// --- Parameters ---` section.
- Terminate every `let` statement with a semicolon.
- Apply `where` filters and `project` columns early where possible.
- Prefer `has` and `has_any` for whole-term indexed search when the semantics fit.
- Explain `mv-expand`, `parse_json`, and join semantics in comments.
- End with a narrow output projection and deterministic `order by`.
- Do not depend on tenant-only custom functions unless they are versioned in this repo.

## Validation

Run:

```bash
python3 scripts/lint_kql.py
python3 scripts/generate_index.py --check
python3 scripts/validate_manifest.py
```

If the manifest check fails, regenerate it:

```bash
python3 scripts/generate_index.py
```

## Pull Requests

Use Conventional Commit-style titles when possible:

```text
feat(identity): add new-country sign-in baseline detection
fix(endpoint): tighten encoded PowerShell token matching
docs(style): clarify KQL metadata header rules
```

Each PR should describe the detection intent, data source, validation evidence, and tuning considerations.
