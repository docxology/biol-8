"""Check that delivered PDF and DOCX files match their Markdown sources."""

from __future__ import annotations

import hashlib
import html
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE_DIRS = ("course", "labs", "homework", "module_keys", "practice_tests", "dashboards")
WORD_NS = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def markdown_text(path: Path, *, for_pdf: bool) -> str:
    text = path.read_text(encoding="utf-8")
    if for_pdf:
        text = re.sub(r"<!--\s*lab:data-table.*?<!--\s*/lab:data-table\s*-->", "", text, flags=re.S)
        text = text.replace("College of the Redwoods, Del Norte Campus", "")
        text = text.replace("BIOL-8: Human Biology", "")
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"<sup>|</sup>|<sub>|</sub>", "", text)
    text = re.sub(r"<[^>]+>", " ", text)
    text = html.unescape(text)
    text = re.sub(r"\{[^}]*\}", " ", text)
    text = re.sub(r"[*_`~]", "", text)
    text = re.sub(r"^#+\s*", "", text, flags=re.M)
    return text.replace("|", " ")


def words(text: str) -> set[str]:
    text = text.replace("–", " ").replace("—", " ").replace("-", "")
    return {
        token
        for token in re.findall(r"[a-z0-9]+", text.lower())
        if not token.isdigit() and len(token) > 1
    }


def pdf_text(path: Path) -> str:
    return subprocess.check_output(
        ["pdftotext", str(path), "-"], text=True, errors="ignore"
    )


def docx_text(path: Path) -> str:
    with zipfile.ZipFile(path) as archive:
        root = ET.fromstring(archive.read("word/document.xml"))
    return " ".join(node.text or "" for node in root.iter(WORD_NS + "t"))


def same_bytes(first: Path, second: Path) -> bool:
    return hashlib.sha256(first.read_bytes()).digest() == hashlib.sha256(second.read_bytes()).digest()


def main() -> int:
    errors: list[str] = []
    checked = 0
    for directory in SOURCE_DIRS:
        for source in sorted((ROOT / directory).glob("*.md")):
            if source.name in {"README.md", "AGENTS.md"}:
                continue
            for suffix, extractor in ((".pdf", pdf_text), (".docx", docx_text)):
                delivered = source.with_suffix(suffix)
                if not delivered.exists():
                    continue
                checked += 1
                for_pdf = suffix == ".pdf"
                missing = words(markdown_text(source, for_pdf=for_pdf)) - words(extractor(delivered))
                if missing:
                    errors.append(f"{delivered.relative_to(ROOT)} is missing source words: {sorted(missing)}")
                flat = ROOT / "ALL_FILES" / delivered.name
                if not flat.exists():
                    errors.append(f"{delivered.relative_to(ROOT)} has no ALL_FILES copy")
                elif not same_bytes(delivered, flat):
                    errors.append(f"{flat.relative_to(ROOT)} differs from {delivered.relative_to(ROOT)}")
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Verified {checked} delivered Markdown/PDF/DOCX pairs and their ALL_FILES copies.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
