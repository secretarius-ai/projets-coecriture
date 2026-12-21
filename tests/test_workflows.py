"""Tests de présence et de contenu des workflows GitHub Actions."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKFLOWS = ROOT / ".github" / "workflows"


def test_ci_workflow_runs_pytest_and_trace_check() -> None:
    ci = WORKFLOWS / "ci.yml"
    assert ci.is_file()
    content = ci.read_text(encoding="utf-8")

    assert "pytest" in content
    assert "python -m traces check ." in content
    assert "python -m traces check projets-coecriture" not in content
    assert "python -m traces check textes" not in content
    assert "3.12" in content
    assert "pip install -e .[dev]" in content


def test_ots_upgrade_workflow_schedules_upgrade_and_opens_pull_request() -> None:
    workflow = WORKFLOWS / "ots-upgrade.yml"
    assert workflow.is_file()
    content = workflow.read_text(encoding="utf-8")

    assert "schedule:" in content
    assert "workflow_dispatch:" in content
    assert "python -m traces upgrade ." in content
    assert "python -m traces check ." in content
    assert "python -m traces upgrade projets-coecriture" not in content
    assert "python -m traces check projets-coecriture" not in content
    assert "python -m traces upgrade textes" not in content
    assert "python -m traces check textes" not in content
    assert "mkdir -p projets-coecriture" not in content
    assert "pull request" in content.lower() or "gh pr" in content or "pull-request" in content
    assert "git push origin main" not in content
    assert "git push origin HEAD:main" not in content
