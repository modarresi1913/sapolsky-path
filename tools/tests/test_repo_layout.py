"""Repository layout integrity: enforces PLAN.md's 'Repository Layout'."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

REQUIRED = [
    "README.md",
    "PLAN.md",
    "LICENSE",
    "CODEOWNERS",
    ".gitignore",
    ".yamllint",
    ".gitlab-ci.yml",
    ".github/workflows/ci.yml",
    "knowledge/README.md",
    "tools/validate_schema.py",
    "tools/dag_checks.py",
    "tools/pii_scrub_selftest.py",
    "tools/test_deletion.py",
    "infra/deploy_staging.sh",
    "docs/decisions/ADR-001-hosted-git.md",
    "docs/decisions/ADR-002-hybrid-model.md",
]


def test_required_files_exist():
    missing = [p for p in REQUIRED if not (ROOT / p).exists()]
    assert missing == [], f"missing repository files: {missing}"


def test_plan_has_anchor_sections():
    plan = (ROOT / "PLAN.md").read_text(encoding="utf-8")
    for section in ("## Acceptance Metrics", "## Release Gate", "## Work Packages"):
        assert section in plan, f"PLAN.md lost section: {section}"
