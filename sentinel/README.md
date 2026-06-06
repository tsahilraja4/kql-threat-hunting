# Sentinel Wrappers

Keep canonical KQL in `queries/`. Add files here only when a query is being packaged for Microsoft Sentinel.

- `analytic-rules/`: scheduled analytics rule wrappers with severity, schedule, lookback, suppression, and entity mapping.
- `hunting/`: Sentinel hunting-query wrappers when UI publishing metadata is needed.

Do not duplicate query logic here without preserving a clear link to the canonical source query.
