# Sapolsky Path

An interactive, diagnostic-style Persian-language tool that builds a personal
causal graph of human behavior from Robert Sapolsky's framework and the
primary literature, through a 5-station adaptive interview.

> **Status:** v0.1 — planning and bootstrap. Internal pilot only; not a
> diagnostic or clinical instrument. See [PLAN.md](PLAN.md) for milestones,
> work packages, acceptance metrics, ethics checklist, and the release gate.

## What is Sapolsky Path?

Sapolsky Path is an open-source research prototype that explains a person's
behavior as the output of layered causes: neurons in the seconds before an
act, hormones and bodily state in the hours to days before, developmental
history in the years before, genes and evolutionary pressures across
generations, and ecology and culture across decades. A five-station adaptive
interview activates the relevant causes on the user's personal copy of a
fully sourced causal graph. Every claim carries an evidence level, a
replication flag, and citations; it is explicitly not a diagnostic or
clinical instrument.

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

## FAQ

**What is Sapolsky Path?**
An open-source research prototype that builds a personal causal graph of
behavior from Robert Sapolsky's layered-causation framework and the primary
literature.

**Is it a diagnostic tool?**
No. It produces influence-focused explanations with uncertainty; it never
diagnoses, predicts violence, or assigns responsibility.

**What are the five interview stations?**
S1 neurons (seconds before the act), S2 hormones and state (hours to days),
S3 development (years), S4 genes and evolution (generations), S5 ecology and
culture (decades to centuries).

**Where does the science come from?**
A versioned knowledge base (`knowledge/`) with evidence levels, replication
flags, and citations; contested findings are kept with reduced weight and
explicit uncertainty notes.

**How is privacy handled?**
Answers are stored as codes, audit logs are PII-free by design and tested in
CI, and full self-service deletion is a blocking M2 requirement.

**Can I use it now?**
v0.1 is an internal pilot only; public release is gated by the ethics and
testing requirements in [PLAN.md](PLAN.md).

## License

MIT — see [LICENSE](LICENSE).
