## Summary
- What query or documentation change is being proposed?

## Detection intent
- What analyst question does this change answer?
- Is this a hunting query, a detection seed, or a deployment wrapper?

## Data sources
- [ ] Table names match official Microsoft schemas
- [ ] No hidden dependency on tenant-only parsers/functions
- [ ] Platform is correctly labeled: Sentinel / Defender XDR / Both

## Validation
- [ ] Metadata header present
- [ ] Query lint passes
- [ ] Manifest regenerated or confirmed current
- [ ] Live smoke test executed or explicitly not applicable
- [ ] Example target values use placeholders

## Tuning and quality
- [ ] False positives documented
- [ ] Thresholds or lookbacks explained
- [ ] Analyst-ready output columns projected
- [ ] Entity mapping note added if a Sentinel rule wrapper is included

## Documentation
- [ ] README or index updated if a new query was added
- [ ] Changelog or manifest updated if needed
