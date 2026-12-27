"""Validate knowledge/ artifacts (WP-M1-6 CI gate).

v0.1 bootstrap behavior:
- If knowledge/ holds neither schema.json nor data files, exit 0 with a
  notice; those files arrive with WP-M1-1..WP-M1-3.
- Once present: every .json / .jsonl file must parse; every .jsonl line must
  be a JSON object with an "id" field. Full JSON Schema validation activates
  automatically once the `jsonschema` package is installed and schema.json
  exists.
"""
import json
import sys
from pathlib import Path


def _load_schema(path):
    with path.open(encoding="utf-8") as fh:
        return json.load(fh)


def _schema_validate(obj, schema, where, errors):
    try:
        import jsonschema
    except ImportError:
        return
    try:
        jsonschema.validate(instance=obj, schema=schema)
    except jsonschema.ValidationError as exc:
        errors.append(f"{where}: schema violation ({exc.message})")


def _check_file(path, schema, errors):
    if path.suffix == ".jsonl":
        lines = path.read_text(encoding="utf-8").splitlines()
        for lineno, line in enumerate(lines, 1):
            if not line.strip():
                continue
            try:
                obj = json.loads(line)
            except json.JSONDecodeError as exc:
                errors.append(f"{path}:{lineno}: invalid JSON ({exc})")
                continue
            if not isinstance(obj, dict) or "id" not in obj:
                errors.append(f"{path}:{lineno}: entry must be an object with an 'id' field")
                continue
            if schema is not None:
                _schema_validate(obj, schema, f"{path}:{lineno}", errors)
    else:
        try:
            obj = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"{path}: invalid JSON ({exc})")
            return
        if schema is not None:
            _schema_validate(obj, schema, str(path), errors)


def main(argv):
    root = Path(argv[1]) if len(argv) > 1 else Path("knowledge")
    if not root.exists():
        print(f"[skip] {root}/ does not exist yet; seeding is WP-M1-1..WP-M1-3")
        return 0
    schema_path = root / "schema.json"
    data_files = sorted(
        p for p in list(root.glob("*.json")) + list(root.glob("*.jsonl"))
        if p.name != "schema.json"
    )
    if not schema_path.exists() and not data_files:
        print(f"[skip] {root}/ holds no schema or data yet; seeding is WP-M1-1..WP-M1-3")
        return 0
    schema = _load_schema(schema_path) if schema_path.exists() else None
    errors = []
    for path in data_files:
        _check_file(path, schema, errors)
    if errors:
        for err in errors:
            print(f"[fail] {err}")
        return 1
    print(f"[ok] {len(data_files)} file(s) validated in {root}/")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
