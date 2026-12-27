# ADR-001: Hosted Git platform and CI

- Status: Accepted (2026-12-27)
- Deciders: team leads; background in PLAN.md, "GitLab Infrastructure"
- Context: A 3-4 person team needs hosted Git, MR/PR review, CI, and a
  container registry. The master plan defaulted to GitLab SaaS over
  self-managed GitLab to avoid patching burden; the team has since chosen
  GitHub as the hosting platform for v0.1.
- Decision: Host on GitHub. The repository ships BOTH pipeline definitions
  running identical gates: `.github/workflows/ci.yml` (primary) and
  `.gitlab-ci.yml` (kept so migration back to GitLab SaaS is a settings
  change, not a rewrite). Governance files (CODEOWNERS, branch protection,
  masked CI variables) work on both hosts.
- Consequences:
  - Both pipeline files must stay in sync when stages change.
  - GitLab-specific templates (Secret Detection) serve the GitLab path;
    GitHub relies on its built-in secret scanning plus the repository's own
    PII scrubber self-test.
  - Self-managed GitLab remains possible but requires a new ADR with a data
    residency justification (PLAN.md, risk R8).
