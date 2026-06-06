# Detection Lifecycle

1. Define the profile search intent.
2. Pick the telemetry plane and canonical table.
3. Write a simple detection-first KQL seed.
4. Add metadata, false-positive notes, tuning knobs, and section comments.
5. Run static lint and manifest checks.
6. Run live smoke tests in a non-production Sentinel or Defender XDR environment.
7. Peer review the query and tuning assumptions.
8. Optionally add Sentinel analytics or hunting wrappers.
9. Tag a release when canonical queries or wrappers materially change.
10. Operate, tune, deprecate, or retire stale content.
