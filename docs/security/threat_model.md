# Threat Model — Sapolsky Path v0.1 (STRIDE-lite)

Status: draft for M1 exit review (WP-M1-7). Revisit at M2 (interview engine)
and M4 (release gate).

## Scope

v0.1 internal pilot only. Components in scope: interview engine (`engine/`),
inference/guardrail/RAG services (`services/`), pilot front-end (`app/`),
audit logs, and the knowledge base (`knowledge/`). Out of scope: public
multi-tenant deployment (blocked by the Release Gate until v1.0 requirements).

## Assets

| ID | Asset | Sensitivity |
|---|---|---|
| A1 | Session answers | High: coded but intimate (childhood, genetics, SES) |
| A2 | Personal DAG outputs | High: inferential profile of a person |
| A3 | Audit logs | Medium: must stay PII-free (metric 10) |
| A4 | Knowledge base integrity | High: fabricated citations poison explanations |
| A5 | Consent records | High: legal/ethical foundation |
| A6 | Team and project credibility | High: over-claiming causes real harm |

## Actors

- T1 internal tester (legitimate user of the pilot)
- T2 curious insider (reads staging logs or repo beyond their role)
- T3 malicious tester (deliberately probes the guardrails)
- T4 indirect injector (smuggles instructions through quoted content fed to the RAG/explanation surfaces)
- T5 future public attacker (v1.0 only; out of scope here, revisit at gate)

## Entry points and trust boundaries

1. Interview input (user text/codes) → engine: untrusted by definition.
2. Explanation/RAG query → services: retrieval is restricted to the closed
   corpus; the corpus itself is repo-controlled (MR + CODEOWNERS).
3. Staging access: access-listed (≤10 testers); no public URL in v0.1.
4. CI secrets: masked and protected variables only.
5. Knowledge base: writable only via reviewed MRs (SA approval enforced).

## STRIDE analysis

| Threat | Vector (v0.1) | Mitigation | Owner |
|---|---|---|---|
| Spoofing | Impersonating a tester to reach staging | Access list on staging; identity check at onboarding; no shared accounts | BE |
| Tampering | Editing KB/DAG to bias outputs (rag_poisoning) | MR-only writes, SA approval, `dag_checks.py` + schema gate in CI; closed-corpus RAG with citation binding | SA + BE |
| Repudiation | Disputing who changed what or what was shown | Append-only `docs/ethics/`; structured audit logs with session ids; logs PII-free by design | BE |
| Information disclosure | PII in logs/exports; leaking other sessions | Coded answers only; scrubber self-test in CI (metric 10); deletion service (WP-M2-4) with 72 h purge | BE |
| Denial of service | Flooding staging during pilot | Low-value target pre-release; staging gate is manual; rate limiting deferred to v1.0 (residual risk) | BE |
| Elevation of privilege | Admin actions without review | No admin surface in v0.1; deploy is a manual CI gate; guardrail code requires SA+BE approval (CODEOWNERS) | BE |

## Residual risks (accepted for v0.1)

- Calibration uses synthetic sessions; real-session drift is monitored in the
  pilot (metric 7 re-check).
- The explanation generator is template-based; emergent unsafe combinations
  are covered by the red-team suite (`knowledge/redteam_scenarios.yaml`),
  executed statically in CI and live in M4 (metric 9).
- Insider trust: CODEOWNERS reduces, but cannot eliminate, malicious review
  bypass; the append-only ethics log preserves evidence if it happens.
