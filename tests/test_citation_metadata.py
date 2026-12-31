"""Keep the planned version separate from published course records."""

from __future__ import annotations

import json
import re
import tomllib
from datetime import date
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def read(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8")


def check_release(version: str, published: str) -> None:
    assert date.fromisoformat(published).isoformat() == published
    assert f"## [{version}] - {published}" in read("CHANGELOG.md").splitlines()
    first = read(f"docs/releases/v{version}.md").splitlines()[0]
    assert f"v{version}" in first and published in first


def test_first_release_keeps_its_original_date() -> None:
    check_release("1.0.0", "2026-12-24")


def test_current_version_agrees_across_public_metadata() -> None:
    citation = yaml.safe_load(read("CITATION.cff"))
    project = tomllib.loads(read("pyproject.toml"))["project"]
    metadata = json.loads(read("codemeta.json"))
    paper = yaml.safe_load(read("docs/manuscript/config.yaml"))["paper"]
    version = project["version"]
    assert re.fullmatch(r"\d{4}\.\d{2}\.\d{2}(?:\.[1-9]\d*)?", version)
    date.fromisoformat(version[:10].replace(".", "-"))
    assert citation["version"] == version == paper["version"] == metadata["version"]
    assert metadata["license"] == "https://spdx.org/licenses/CC-BY-NC-4.0"
    assert citation["license"] == "CC-BY-NC-4.0"
    entries = [line for line in read("CHANGELOG.md").splitlines()
               if line.startswith(f"## [{version}]")]
    assert len(entries) == 1
    if "date-released" in citation:
        check_release(version, str(citation["date-released"]))
    else:
        assert entries == [f"## [{version}] (planned)"]
        assert not (ROOT / f"docs/releases/v{version}.md").exists()
