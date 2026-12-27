# knowledge/

Seeded in M1 (see PLAN.md, "Work Packages"):

- `schema.json` — WP-M1-1
- `sapolsky_dag.json` — WP-M1-2
- `knowledge_base.jsonl` — WP-M1-3
- `definitions.md` — WP-M1-4
- `redteam_scenarios.yaml` — WP-M1-5

CI gates for these files live in `tools/validate_schema.py` and
`tools/dag_checks.py`; they are non-blocking until the files exist, then
become merge-blocking.
