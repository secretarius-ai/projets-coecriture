"""Smoke test du squelette CLI traces."""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"


def test_cli_help_lists_four_subcommands() -> None:
    env = os.environ.copy()
    existing = env.get("PYTHONPATH", "")
    env["PYTHONPATH"] = str(TOOLS) if not existing else f"{TOOLS}{os.pathsep}{existing}"

    result = subprocess.run(
        [sys.executable, "-m", "traces", "--help"],
        cwd=ROOT,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 0, result.stderr
    help_text = f"{result.stdout}\n{result.stderr}"
    for command in ("prepare", "stamp", "upgrade", "check"):
        assert command in help_text
