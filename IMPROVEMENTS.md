# Tinman specification improvement checklist

Run both validators against every change to a schema or pinned fixture.

## Verified locally

- [x] Define draft case, observation, event and report schemas with local references.
- [x] Pin the fixture manifest and verify the same five valid and three invalid examples in Python and TypeScript.

## Before release

- [ ] Extend negative cases to cover conflicting IDs and inconsistent report denominators.
- [ ] Record each consumer version and supported event kinds for every published schema.
- [ ] Confirm versioning, licensing and release ownership before distributing the specification.
