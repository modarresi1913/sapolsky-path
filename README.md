# Sapolsky Path

An interactive, diagnostic-style Persian-language tool that builds a personal
causal graph of human behavior from Robert Sapolsky's framework and the
primary literature, through a 5-station adaptive interview.

> **Status:** v0.1 — planning and bootstrap. Internal pilot only; not a
> diagnostic or clinical instrument. See [PLAN.md](PLAN.md) for milestones,
> work packages, acceptance metrics, ethics checklist, and the release gate.

## Repository layout

Compressed view (full version with conventions: PLAN.md, "Repository Layout"):

```text
sapolsky-path/
├── PLAN.md            # master plan: milestones, WPs, metrics, risks, timeline
├── knowledge/         # M1: schema, causal DAG, evidence base, glossary, red-team seeds
├── engine/            # M2: adaptive interview engine, personal DAG builder
├── services/          # M3: inference, ethical guardrail, RAG, explanations
├── app/               # pilot front-end
├── eval/              # M4: red-team runner, evaluation report
├── docs/              # ethics sign-offs (append-only), ADRs, pilot docs
├── tools/             # CI validation scripts (schema, DAG integrity, PII scrubber)
└── infra/             # deploy manifests (staging lands in WP-M4-3)
```

## CI

`.gitlab-ci.yml` and `.github/workflows/ci.yml` run the same gates: lint,
knowledge validation, DAG integrity, tests, PII scrubber self-test. Stages
that depend on artifacts not yet authored (Docker build, staging deploy) are
conditional or manual, so the pipeline is green from the bootstrap commit and
tightens as work packages land. The hosting decision and its consequences are
recorded in `docs/decisions/ADR-001-hosted-git.md`.

## Development

Python 3.10+. `tools/` is stdlib-only; the tests use pytest:

```bash
python -m pip install pytest
python -m pytest tools -q
python tools/pii_scrub_selftest.py
```

## Setup checklist for the team

1. Replace the role handles in `CODEOWNERS` with real usernames.
2. Protect `main`: MR/PR only, one approval, no force push.
3. Create milestones/labels `M1`-`M4` and one issue per WP (WP ids in PLAN.md).
4. Keep secrets in CI/CD variables (masked + protected) — never in the repo.

## License

MIT — see [LICENSE](LICENSE).
