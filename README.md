# Tinman specification

This repository defines portable records shared by independent agent tools. Producers and readers can use the files locally. The specification runs no service and grants no permissions.

[Improvement checklist](IMPROVEMENTS.md) · [Compatibility](compatibility.md)

| Document | Purpose |
|---|---|
| [Case v1](case-v1.schema.json) | A stable case ID, version, pack and evaluation rule |
| [Observation v1](observation-v1.schema.json) | A recorded input for evaluation |
| [Event v2](event-v2.schema.json) | One occurrence with producer, time, identity and origin |
| [Report v2](report-v2.schema.json) | A manifest, completion state, summary and case results |

## Validate locally

```bash
python -m pip install 'jsonschema[format]>=4.18,<5'
python check.py
npm ci
npm test
```

Both validators use the same [fixture manifest](manifest.json). Resolve schema references locally. Reject incompatible major versions, preserve unsupported event kinds as data and treat conflicting duplicates as errors. Test readers before switching a writer to a new version.
