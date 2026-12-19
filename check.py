"""Run from the repository root with jsonschema[format] installed."""

import json
from hashlib import sha256
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource

schemas = {
    p.name.split(".")[0]: json.loads(p.read_bytes())
    for p in Path(".").glob("*.schema.json")
}
registry = Registry().with_resources(
    (v["$id"], Resource.from_contents(v)) for v in schemas.values()
)
for path, item in json.loads(Path("manifest.json").read_bytes()).items():
    raw = Path(path).read_bytes()
    assert sha256(raw).hexdigest() == item["sha256"]
    schema = schemas[item["schema"]]
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(
        schema, registry=registry, format_checker=FormatChecker()
    )
    assert validator.is_valid(json.loads(raw)) == item["valid"], path
    print("OK", path)
