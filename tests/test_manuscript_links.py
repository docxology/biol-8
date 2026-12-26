"""The manuscript validation gate reports missing generated figures with a fix command."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECKER = ROOT / ".github" / "scripts" / "check_manuscript.py"


def _fixture(tmp_path: Path) -> Path:
    manuscript = tmp_path / "docs" / "manuscript"
    manuscript.mkdir(parents=True)
    (manuscript / "config.yaml").write_text(
        "paper:\n  title: Fixture\n  version: \"1.0.0\"\nfiles:\n  - 00_abstract.md\n",
        encoding="utf-8",
    )
    (manuscript / "00_abstract.md").write_text(
        "![Course inventory](../../output/figures/course-inventory.png)\n", encoding="utf-8"
    )
    (manuscript / "references.bib").write_text("@misc{example, title={Example}}\n", encoding="utf-8")
    return tmp_path


def test_missing_generated_figure_fails_with_actionable_message(tmp_path: Path) -> None:
    root = _fixture(tmp_path)
    result = subprocess.run(
        [sys.executable, str(CHECKER), "--root", str(root)],
        cwd=ROOT,
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
    )
    assert result.returncode == 1
    output = result.stdout + result.stderr
    assert "manuscript.links" in output
    assert "docs.reproduce_inventory" in output


def test_generated_figure_resolves_manuscript_link(tmp_path: Path) -> None:
    root = _fixture(tmp_path)
    figure = root / "output" / "figures" / "course-inventory.png"
    figure.parent.mkdir(parents=True)
    figure.write_bytes(b"png")
    result = subprocess.run(
        [sys.executable, str(CHECKER), "--root", str(root)],
        cwd=ROOT,
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert "manuscript.links" in result.stdout
