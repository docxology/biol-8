"""Match the numbers on student tests to the distributed answer keys."""

import re
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize("number", ["03", "04"])
def test_key_matches_question_numbers(number: str) -> None:
    test = ROOT / "practice_tests" / f"practice-test-{number}.md"
    questions = re.findall(r"^\*\*(\d+)\.\*\*", test.read_text(encoding="utf-8"), re.M)
    assert questions

    key = test.with_name(f"{test.stem}_key.md")
    answers = re.findall(r"^(\d+)\. ", key.read_text(encoding="utf-8"), re.M)
    assert answers == questions

    pdf = key.with_suffix(".pdf")
    text = subprocess.check_output(["pdftotext", "-layout", str(pdf), "-"], text=True)
    assert re.findall(r"^\s*(\d+)\.\s", text, re.M) == questions

    for source in (key, pdf):
        assert (ROOT / "ALL_FILES" / source.name).read_bytes() == source.read_bytes()
