# ADR-002: Hybrid inference model for v0.1 (weighted DAG + calibrated confidence)

- Status: Accepted (2026-12-27)
- Context: The M3 exit criterion in PLAN.md calls for "probabilistic output".
  A full Bayesian network needs conditional probability tables per node,
  which cannot be estimated responsibly before the knowledge base (M1) and
  pilot data exist.
- Decision: v0.1 ships a hybrid — weighted-DAG propagation with per-node
  calibrated confidence scores (target ECE <= 0.10 on seeded synthetic
  sessions), always displayed with uncertainty. Edges store
  (weight, confidence) pairs so the schema is forward-compatible.
- Upgrade path (v0.2): estimate CPTs from knowledge-base effect sizes plus
  advisor elicitation; posterior updates via a Bayesian-network library
  (e.g., pgmpy). The explanation layer stays path-based. Trigger: pilot ECE
  above 0.10 on real sessions, or advisor request for sharper uncertainty
  (PLAN.md, "Model Roadmap").
- Consequences: explanation wording must qualify confidence; "probabilistic
  output" for v0.1 means calibrated scores, not Bayesian posteriors.
