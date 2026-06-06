# Workflow Templates

These files are ready-to-use GitHub Actions workflow templates.

They are stored here instead of `.github/workflows/` because the current GitHub credential available to this environment cannot create or update workflow files without the `workflow` permission scope.

After enabling that scope, copy these files into `.github/workflows/`:

```text
docs/workflows/ci.yml -> .github/workflows/ci.yml
docs/workflows/live-smoke.yml -> .github/workflows/live-smoke.yml
docs/workflows/release.yml -> .github/workflows/release.yml
```
