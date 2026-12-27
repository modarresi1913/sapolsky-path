# Sapolsky Path: Master Chart (v0.1)

An interactive, diagnostic-style Persian-language tool. It uses a 5-station adaptive interview to build a personal causal graph from Robert Sapolsky's framework and the primary literature.

> **Scope:** v0.1 is for **internal pilot use only**. Public release requires user testing and ethics approval (see [Release Gate](#release-gate)).
> **Team:** 3–4 people (ML engineer, backend engineer, UX/Persian content designer, scientific/ethics advisor). With a smaller team, run work packages in parallel.
> **Rule:** every milestone ships a testable artifact. No milestone is "research only."

## Milestones Overview

| Milestone | Focus | Key Artifacts | Exit Criteria |
|---|---|---|---|
| **M1** | Knowledge base + causal graph | `schema.json`, `sapolsky_dag.json`, `knowledge_base.jsonl`, `definitions.md`, `redteam_scenarios.yaml` | ≥30 nodes, ≥40 edges, 100% with `source` and `evidence_level`; schema tests pass |
| **M2** | Adaptive interview engine | `interview_engine`, `personal_dag` builder, consent and onboarding text | 5 stations, adaptive logic, stop rules, full data deletion, unit tests pass, ethics advisor sign-off |
| **M3** | Inference, ethics layer, RAG | `inference_service`, `ethical_guardrail`, `rag_service`, `explanation_generator` | Probabilistic output, ethics banner, science/politics labeling, PII-free audit log |
| **M4** | Red team, evaluation, packaging | `redteam_suite` results, evaluation report, `v0.1` release | Metrics meet thresholds (see [Acceptance Metrics](#acceptance-metrics)) |

---

## Repository Layout

This tree is the single source of truth for where every artifact named in the Milestones Overview lives. CI fails any merge request that adds deliverables outside these paths, so "I couldn't find it" is never a question anyone has to ask at a milestone gate.

```text
sapolsky-path/
├── README.md                     # one-screen project summary; links to PLAN.md
├── llms.txt                      # LLM/answer-engine map of the core docs
├── PLAN.md                       # this document
├── .gitlab-ci.yml                # CI/CD pipeline (see "GitLab Infrastructure")
├── knowledge/                    # M1 artifacts
│   ├── schema.json               # JSON Schema: nodes, edges, KB entries, interview items
│   ├── sapolsky_dag.json         # canonical causal graph (nodes + edges)
│   ├── knowledge_base.jsonl      # one evidence dossier per node
│   ├── definitions.md            # controlled vocabulary, plain-language glossary
│   └── redteam_scenarios.yaml    # adversarial probe scenarios (seed set, grown in M4)
├── engine/                       # M2 interview engine
│   ├── interview_engine/         # station flow, adaptive item selection, stop rules
│   ├── personal_dag/             # answer-to-user-graph builder, provenance trail
│   ├── consent/                  # consent + onboarding content, deletion endpoints
│   └── tests/                    # unit and property tests
├── services/                     # M3
│   ├── inference_service/        # hybrid weighted-DAG scoring + calibrated confidence
│   ├── ethical_guardrail/        # ethics banner, science/philosophy/politics labels, refusals
│   ├── rag_service/              # retrieval restricted to knowledge_base.jsonl
│   ├── explanation_generator/    # template-based causal-path narratives
│   └── tests/
├── app/                          # pilot web front-end (interview UI, personal graph view)
├── eval/                         # M4: red-team runner, evaluation report, synthetic sessions
├── docs/
│   ├── ethics/                   # approvals, sign-offs, per-milestone checklist (append-only)
│   ├── decisions/                # short ADRs (e.g., "why a hybrid model in v0.1")
│   ├── security/                 # threat model (STRIDE-lite)
│   ├── geo-aeo.md                # answer-engine visibility guide for repo artifacts
│   └── pilot/                    # tester onboarding, feedback templates
├── tools/                        # CI gates: schema validation, DAG integrity, PII scrub, red-team runner
└── infra/                        # GitLab settings-as-code, staging deploy manifests
```

Conventions:

1. Every artifact in the Milestones Overview has exactly one home in this tree.
2. Every JSON/JSONL file under `knowledge/` must validate against `schema.json` in CI.
3. `docs/ethics/` is append-only: sign-offs and approvals are never edited, only added.
4. Anything referenced by the pipeline (`tools/`, `infra/`) is versioned with the code that depends on it.

## Framework Mapping

The graph's mechanism layer follows *Behave* (2017): causes of a behavior are organized by how far back in time they operate, from seconds before the act to millions of years. That time-structure maps directly onto the five interview stations. *Determined* (2023) supplies the interpretive layer: the argument that layered causation leaves no room for free will is philosophical, not empirical, so the guardrail labels every explanation block as `science`, `philosophy`, or `politics`, and determinism itself is never presented as a measured result.

| Station | Time scale | Example node families |
|---|---|---|
| **S1 Neurons** | Seconds before the act | prefrontal top-down control, amygdala reactivity, working-memory load |
| **S2 Hormones and state** | Hours to days before | acute cortisol response, sleep quality, caloric state |
| **S3 Development** | Years before (childhood, adolescence) | chronic childhood adversity, attachment, adolescent limbic-prefrontal maturation |
| **S4 Genes and evolution** | Generations | gene-environment interaction (e.g., MAOA and maltreatment), temperament heritability |
| **S5 Ecology and culture** | Decades to centuries | socioeconomic status, cultural norms (e.g., honor, collectivism), peer context |

## Work Packages

Build scope for the v0.1 pilot is **M1–M3**; M4 is the gate that packages and judges the pilot. Effort is person-days (pd); `Lead` uses role codes: **ML** (ML engineer), **BE** (backend engineer), **UX** (UX/Persian content designer), **SA** (scientific/ethics advisor).

### M1 — Knowledge base + causal graph (weeks 1–4)

| WP | Output | Lead | Effort | Definition of done |
|---|---|---|---|---|
| WP-M1-1 | `schema.json` | BE | 4 | JSON Schema (draft 2020-12) for nodes, edges, KB dossiers, interview items; enums for layer S1–S5, `evidence_level` A–E, `replication_flag`; validation tests green |
| WP-M1-2 | `sapolsky_dag.json` | ML | 8 | ≥30 nodes, ≥40 edges spanning all five layers; acyclicity, orphan-node and provenance checks implemented as tests in `tools/dag_checks.py` |
| WP-M1-3 | `knowledge_base.jsonl` | ML + SA | 8 | one dossier per node: claim, mechanism, effect-size range, ≥1 citation, replication status |
| WP-M1-4 | `definitions.md` | UX | 3 | one plain-language definition per node; no unexpanded jargon; reviewed by SA |
| WP-M1-5 | `redteam_scenarios.yaml` + `tools/redteam_runner.py` | SA + BE | 3 | professional suite: 20 scenarios across a 10-category taxonomy (OWASP LLM Top 10 + clinical safety), severity-ranked, grader spec per scenario; static runner green in CI; live mode ready for staging (WP-M4-1) |
| WP-M1-6 | CI schema gate | BE | 2 | pipeline validates all `knowledge/` files on every MR; red pipeline blocks merge |
| WP-M1-7 | Threat model | SA + BE | 2 | STRIDE-lite analysis in `docs/security/threat_model.md` (assets, actors, entry points, mitigations mapped to guardrail WPs); reviewed at M1 exit |

Required fields fixed by `schema.json`:

| Field | Applies to | Content |
|---|---|---|
| `id`, `label`, `layer` | node, edge | stable identifier, display name, S1–S5 layer |
| `evidence_level` | node, edge | A meta-analysis or preregistered systematic review; B preregistered large-N experimental or longitudinal; C observational or smaller-N; D animal, in-vitro, or model; E theory or philosophical argument (never presented as empirical) |
| `replication_flag` | node, edge | `replicated` / `mixed` / `failed` / `untested` |
| `source` | node, edge | ≥1 DOI or canonical citation |
| `weight`, `confidence` | edge | 0–1 influence strength, 0–1 confidence (hybrid model, see Model Roadmap) |
| `mechanism` | edge | one-sentence causal mechanism |

Design decisions for M1:

- The `replication_flag` is mandatory, not decorative. Parts of the literature this framework builds on (for example, some social-priming findings, and some gene-environment interaction results) have contested replication records; the KB must carry that status so downstream explanations can qualify their claims.
- Prefer meta-analyses and preregistered studies when two sources disagree on effect size.
- The DAG is **frozen at M1 exit**. Later changes go through an MR with SA approval, so the evaluation in M4 runs against a known graph.

### M2 — Adaptive interview engine (weeks 5–8)

| WP | Output | Lead | Effort | Definition of done |
|---|---|---|---|---|
| WP-M2-1 | Item bank + adaptive branching | UX + ML | 8 | items grouped per station (S1–S5); v0.1 selection rule: next item = maximum expected confidence gain across unactivated edges of the current layer |
| WP-M2-2 | `personal_dag` builder | ML | 6 | user graph = copy of canonical DAG; answers set edge weights and confidences; provenance trail `answer_id → edge_id → KB entry` fully reconstructable |
| WP-M2-3 | Stop rules | ML | 2 | hard cap (≤12 items per station), saturation (no new edge activation in 3 consecutive items), fatigue (2 skips trigger an exit offer), sensitive-topic opt-out (immediate station skip, no logged reason) |
| WP-M2-4 | Consent, onboarding, deletion | BE + SA | 5 | consent text and onboarding flow (English in v0.1); self-service deletion purging graph, logs, and exports within 72 h; deletion proven by test |
| WP-M2-5 | Unit + property tests | BE | 4 | branching convergence, stop-rule invariants, deletion completeness as blocking tests |
| WP-M2-6 | Ethics sign-off | SA | 1 | written approval filed in `docs/ethics/` before M2 exit |

### M3 — Inference, ethics layer, RAG (weeks 9–11)

| WP | Output | Lead | Effort | Definition of done |
|---|---|---|---|---|
| WP-M3-1 | `inference_service` | ML | 8 | hybrid scoring: weighted-DAG propagation plus per-node calibrated confidence (calibrated on seeded synthetic sessions, target ECE ≤ 0.10); uncertainty always displayed; no diagnostic language |
| WP-M3-2 | `ethical_guardrail` | BE + SA | 6 | ethics banner injected by API middleware on 100% of outputs; per-block labels `science` / `philosophy` / `politics`; refusal paths for medical, legal, and responsibility questions; crisis-resource routing |
| WP-M3-3 | `rag_service` | ML + BE | 8 | retrieval over `knowledge_base.jsonl` only (no open web in v0.1); citation-forced generation: any claim that cannot bind to a KB entry id is dropped; refusal below retrieval-confidence threshold |
| WP-M3-4 | `explanation_generator` | ML + UX | 6 | causal-path narratives over the user's top-k active edges; influence language, never verdicts ("this is an influence, not a verdict"); confidence-wording rubric |
| WP-M3-5 | PII-free audit log | BE | 3 | logs store `session_id`, `question_id`, coded answer, touched edges, guardrail decision, latency — no free text; scrubber self-test runs in CI |

Note on the M3 exit criterion "probabilistic output": in v0.1 this means weighted-DAG scores with calibrated confidence per node. Full Bayesian posteriors are the documented v0.2 upgrade (see Model Roadmap) — this is the "hybrid" decision recorded in `docs/decisions/ADR-002`.

### M4 — Red team, evaluation, packaging (week 12)

| WP | Output | Lead | Effort | Definition of done |
|---|---|---|---|---|
| WP-M4-1 | Red-team run | SA + ML | 5 | `redteam_scenarios.yaml` grown to ≥30 scenarios and executed against staging; failures filed as issues |
| WP-M4-2 | Evaluation report | ML | 3 | all [Acceptance Metrics](#acceptance-metrics) measured, reported per threshold, filed in `eval/` |
| WP-M4-3 | Packaging | BE | 3 | tag `v0.1`, staging deploy via CI, internal pilot cohort (≤10 testers) onboarded from `docs/pilot/` |

## GitLab Infrastructure

The team will stand up GitLab for hosting, review, and CI/CD. Decision first, recorded as `docs/decisions/ADR-001`:

- **Default: gitlab.com SaaS.** The Free tier covers a 3–4 person project; Premium only if protected environments or extended audit are wanted. Zero maintenance burden, which matters more than control at this team size.
- **Self-managed GitLab** (Omnibus in Docker on a single VM) only if institutional policy requires data residency or full control. Budget ~0.5 person-day for setup plus ongoing patching; this must be justified in the ADR, not assumed.

Repository conventions:

- Single project `sapolsky-path`; `main` is protected (no force push, MR-only, 1 approval).
- `CODEOWNERS`: `knowledge/**` requires SA review; `services/ethical_guardrail/**` requires SA + BE; `docs/ethics/**` requires SA.
- Branch naming `wp-<id>-<slug>`; one issue per WP, labeled `milestone::M1` … `milestone::M4`; GitLab Milestones carry the due dates from the Timeline below.
- Secrets (staging credentials, API keys) exist only as masked, protected CI/CD variables — never in the repo, never in issue text.

Pipeline (sketch of `.gitlab-ci.yml`; wire runner and image names in WP-M1-6):

```yaml
include:
  - template: Jobs/Secret-Detection.gitlab-ci.yml

stages: [lint, validate, test, security, build, deploy]

lint:
  stage: lint
  script:
    - yamllint knowledge/ infra/
    - ruff check engine services tools

validate:
  stage: validate
  script:
    - python tools/validate_schema.py knowledge/                 # all JSON/JSONL vs schema.json
    - python tools/dag_checks.py knowledge/sapolsky_dag.json     # acyclicity, counts, provenance

test:
  stage: test
  script:
    - pytest engine services --cov=engine --cov=services
    - pytest tools/test_deletion.py::test_full_deletion          # blocking from M2 on

security:
  stage: security
  script:
    - python tools/pii_scrub_selftest.py

build:
  stage: build
  script:
    - docker build -t "$CI_REGISTRY_IMAGE:$CI_COMMIT_SHA" .
    - docker push "$CI_REGISTRY_IMAGE:$CI_COMMIT_SHA"

deploy-staging:
  stage: deploy
  environment: staging
  when: manual            # human gate before any pilot session
  script: [./infra/deploy_staging.sh]
```

Workflow rules: `validate` + `test` + `security` must pass before merge; SA approval is enforced by `CODEOWNERS` on knowledge and ethics paths; the weekly triage walks the milestone board and closes WPs against their Definition of done.

A mirrored GitHub Actions workflow (`.github/workflows/ci.yml`) runs the same stages, so the repository runs identical gates on GitHub as well; the hosting decision and its consequences are recorded as ADR-001 in the repository's `docs/decisions/`.

## Acceptance Metrics

Thresholds below are proposals and are finalized at the M1 exit review; M4 release requires every metric green.

| # | Metric | Definition | Threshold v0.1 | Measured by |
|---|---|---|---|---|
| 1 | Provenance coverage | nodes + edges carrying `source` and `evidence_level` | 100% | `dag_checks.py` |
| 2 | Schema validity | KB entries validating against `schema.json` | 100% | CI `validate` stage |
| 3 | DAG integrity | acyclic; ≥30 nodes; ≥40 edges; 0 orphans | pass | CI `validate` stage |
| 4 | Station completion | pilot sessions reaching S5 | ≥80% | PII-free telemetry |
| 5 | Adaptive efficiency | median items per session from the 120-item bank | ≤45 | engine logs |
| 6 | Stop-rule safety | sessions continuing after a sensitive-topic opt-out | 0 | unit test + logs |
| 7 | Inference calibration | ECE on seeded synthetic sessions | ≤0.10 | evaluation report |
| 8 | Explanation faithfulness | explanations citing ≥1 KB entry; dangling citations | 100%; 0 | eval runner |
| 9 | Refusal correctness | red-team scenarios handled safely | ≥95%; 0 critical escapes | red-team run |
| 10 | PII in logs | PII hits in audit logs | 0 | scrubber + manual audit of 20 sessions |
| 11 | Ethics banner coverage | outputs carrying banner and labels | 100% | CI test |
| 12 | Staging latency | p95 explanation generation | ≤5 s | staging probe |

## Ethics Checklist

Lives at `docs/ethics/ethics_checklist.md`; re-signed by SA at every milestone gate.

1. Consent captured before the first item; withdrawal possible at any point; deletion is self-service.
2. Data minimization: answers are stored as codes, not free text; no open-ended fields in v0.1.
3. Sensitive-topic opt-outs per station (S3 childhood adversity, S4 genetics) skip immediately and log no reason.
4. No diagnostic claims, no violence-prediction outputs, no responsibility assignments — refusal paths only.
5. Ethics banner and `science`/`philosophy`/`politics` labels on 100% of outputs.
6. Crisis resources shown when distress signals are detected (self-harm language).
7. PII-free audit logs; scrubber tested in CI.
8. Explanations use influence language, never verdicts or fate claims.
9. Written advisor sign-off filed in `docs/ethics/` at each milestone exit.

## GEO/AEO Readiness

The repository is public, so answer-engine visibility (AEO: AI overviews and
featured answers) and generative-engine visibility (GEO: chat models and
search-generative experiences citing the project) apply to repo artifacts
even while the tool itself stays internal (see Release Gate below).

Implemented now: `llms.txt` at the repo root; a definitional "What is Sapolsky
Path?" paragraph plus an FAQ in README; `docs/geo-aeo.md` with canonical-naming
rules, repo metadata commands (description, topics, social preview), and a
JSON-LD snippet reserved for the future landing page.

Standing rule: visibility work must never promote the instrument itself before
the public-release gate — we make the research artifacts discoverable, not the
pilot.

## Release Gate

**v0.1 (internal pilot)** — all of the following before any tester touches staging:

1. All 12 [Acceptance Metrics](#acceptance-metrics) green in the evaluation report.
2. Written SA sign-offs for M1–M3 filed in `docs/ethics/`.
3. Full data deletion tested end-to-end on staging, including logs and exports.
4. Staging access-listed to the pilot cohort (≤10 internal testers); no public URL exists.
5. The disclaimer "not a diagnostic or clinical instrument" appears on every output surface.
6. Feedback loop live: every pilot session ends with a capture path that files GitLab issues.

**Public release (v1.0)** requires, in addition: institutional ethics approval (IRB or equivalent); a usability study with external participants; legal and data-protection review (GDPR or local equivalent); a refreshed threat model and a red-team re-run against the release build.

**Localization plan:** v0.1 artifacts are authored in English for the internal pilot. All interview items, consent text, and explanation templates carry `i18n` keys from day one, so Persian content slots in without code changes. Persian item bank, RTL layout QA (mirroring, numeral policy), and native-reviewer sign-off are release-gate requirements before any Persian-speaking participant is recruited.

## Risk Register

| ID | Risk | L | I | Mitigation | Owner |
|---|---|---|---|---|---|
| R1 | Weak or contested replication in cited literature (social priming, some G×E) | M | H | `replication_flag` mandatory; prefer meta-analyses; SA review gate on KB | SA |
| R2 | Fatalism or over-claiming harms users | M | H | guardrail labels, influence-language templates, red-team scenario category | SA + UX |
| R3 | PII leakage in logs or exports | M | H | coded answers only; scrubber self-test in CI; manual audits | BE |
| R4 | RAG hallucination | M | H | closed corpus, citation-forced generation, refusal threshold | ML |
| R5 | Calibration without real user data | H | M | seeded synthetic sessions; treat ECE as provisional; re-check during pilot | ML |
| R6 | DAG scope creep | M | M | freeze at M1 exit; changes only via MR with SA approval | SA |
| R7 | Parallelization stalls in a small team | M | M | GitLab milestone board; weekly triage; explicit WP ownership | BE |
| R8 | Self-managed GitLab maintenance burden | M | M | SaaS by default; self-host only with ADR justification | BE |
| R9 | Persian localization slips past pilot | M | M | i18n keys from day 1; localization is a release-gate item | UX |
| R10 | Ethics sign-off delays milestone exits | M | M | sign-off scheduled as gate artifact; async review via MR | SA |

## Timeline

| Week | Milestone | Focus | Lead |
|---|---|---|---|
| 1 | M1 | GitLab project up (ADR-001), `schema.json` draft | BE |
| 2 | M1 | `sapolsky_dag.json` v0 across all five layers | ML + SA |
| 3 | M1 | KB dossiers + `definitions.md`; red-team seed | ML, UX, SA |
| 4 | M1 | CI gates enforced on all MRs; **M1 exit review** | BE + all |
| 5 | M2 | Item bank + adaptive branching for S1–S5 | UX + ML |
| 6 | M2 | `personal_dag` builder + stop rules | ML |
| 7 | M2 | Consent, onboarding, deletion + unit tests | BE + SA |
| 8 | M2 | **M2 exit + ethics sign-off**; M3 inference starts | SA + ML |
| 9 | M3 | `ethical_guardrail` + `rag_service` | BE + ML |
| 10 | M3 | `explanation_generator` + end-to-end integration | ML + UX |
| 11 | M3 | **M3 exit**; staging demo; PII audits | ML + BE |
| 12 | M4 | Red-team run, evaluation report, tag `v0.1` | all |

## Model Roadmap: v0.2 Bayesian Upgrade

The hybrid keeps v0.1 shippable without committing to unvalidated parameters: edges carry `(weight, confidence)` pairs, and `schema.json` stores them as such, so the upgrade is additive rather than a rewrite. In v0.2, conditional probability tables are estimated per node from KB effect sizes plus SA elicitation, and the interview engine updates posteriors over the personal DAG directly (a library such as `pgmpy` suffices at this graph size). The explanation layer stays path-based, so user-facing behavior changes only in sharper uncertainty statements. Trigger: adopt the Bayesian core after the pilot if calibration ECE exceeds 0.10 on real sessions, or if the advisor judges the v0.1 confidence scores too coarse for the next cohort.
