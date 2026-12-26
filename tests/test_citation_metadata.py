"""Keep citation metadata aligned with the changelog release record."""

from __future__ import annotations

import re
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _citation_field(text: str, field: str) -> str:
    match = re.search(rf"^{re.escape(field)}:\s*\"?([^\"\n]+)\"?\s*$", text, re.MULTILINE)
    assert match, f"missing {field} in CITATION.cff"
    return match.group(1).strip()


def test_citation_release_fields_match_project_and_changelog() -> None:
    citation = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
    version = _citation_field(citation, "version")
    date_released = _citation_field(citation, "date-released")
    assert version == project["version"]
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    assert f"## [{version}] - {date_released}" in changelog
    release = (ROOT / "docs" / "releases" / f"v{version}.md").read_text(encoding="utf-8")
    assert date_released in release.splitlines()[0]
