"""Check that delivered PDF and DOCX files match their Markdown sources.

The comparison runs in both directions: every word in the Markdown must be
present in the delivery, and the delivery may not retain words removed from
the source. Numeric tokens are compared so changed values are caught. Text
that comes from the document template (headers, footers, and name/date form
fields) and from data-table markup is allowlisted. Requires ``pdftotext``
from poppler-utils for PDF text extraction.
"""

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

TEMPLATE_WORDS = {
    "biol8",
    "human",
    "biology",
    "college",
    "redwoods",
    "del",
    "norte",
    "campus",
    "name",
    "date",
}

EXTRACTION_ALLOWLIST = {
    "labs/lab-09_inheritance.pdf": {"cx", "cy"},
    "labs/lab-10_review.pdf": {"ne"},
}

DATA_TABLE_RE = re.compile(
    r"<!--\s*lab:data-table(.*?)-->(.*?)<!--\s*/lab:data-table\s*-->",
    flags=re.S,
)


def normalize_markdown(text: str) -> str:
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r"^```[^\n]*\n(.*?)^```", r"\1", text, flags=re.S | re.M)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(
        r"<((?:https?|mailto):[^>]+)>",
        lambda match: f" {match.group(1)} ",
        text,
    )
    text = re.sub(r"<([^ <]+@[^ <]+)>", r" \1 ", text)
    text = re.sub(r"</?su[bp]>", "", text)
    text = re.sub(r"<[^>]+>", " ", text)
    text = html.unescape(text)
    text = re.sub(r"\{[^}]*\}", " ", text)
    text = re.sub(r"[*_`~]", "", text)
    text = re.sub(r"^#+\s*", "", text, flags=re.M)
    text = re.sub(r"^\s*\d+\.\s+", "", text, flags=re.M)
    return text.replace("|", " ")


def markdown_text(path: Path) -> str:
    return normalize_markdown(path.read_text(encoding="utf-8"))


def optional_markdown_text(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    parts = [f"{attrs} {body}" for attrs, body in DATA_TABLE_RE.findall(text)]
    return normalize_markdown(" ".join(parts))


def words(text: str) -> set[str]:
    text = text.lower().replace("–", " ").replace("—", " ").replace("-", "")
    return {
        token
        for token in re.findall(r"[a-z0-9]+", text)
        if len(token) > 1 or token.isdigit()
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


def delivery_errors(source: Path, delivered: Path, extractor, root: Path) -> list[str]:
    relative = str(delivered.relative_to(root))
    source_words = words(markdown_text(source))
    optional_words = words(optional_markdown_text(source))
    delivered_words = words(extractor(delivered))
    allowed = TEMPLATE_WORDS | EXTRACTION_ALLOWLIST.get(relative, set())

    missing = source_words - delivered_words - allowed - optional_words
    stale = {
        token
        for token in delivered_words - source_words - allowed - optional_words
        if not token.isdigit()
    }
    errors: list[str] = []
    if missing:
        errors.append(f"{relative} is missing source words: {sorted(missing)}")
    if stale:
        errors.append(f"{relative} contains stale text not in the source: {sorted(stale)}")
    return errors


def check_tree(root: Path = ROOT) -> tuple[int, list[str]]:
    errors: list[str] = []
    checked = 0
    for directory in SOURCE_DIRS:
        for source in sorted((root / directory).glob("*.md")):
            if source.name in {"README.md", "AGENTS.md"}:
                continue
            for suffix, extractor in ((".pdf", pdf_text), (".docx", docx_text)):
                delivered = source.with_suffix(suffix)
                if not delivered.exists():
                    continue
                checked += 1
                errors.extend(delivery_errors(source, delivered, extractor, root))
                flat = root / "ALL_FILES" / delivered.name
                if not flat.exists():
                    errors.append(
                        f"{delivered.relative_to(root)} has no ALL_FILES copy"
                    )
                elif not same_bytes(delivered, flat):
                    errors.append(
                        f"{flat.relative_to(root)} differs from {delivered.relative_to(root)}"
                    )
    return checked, errors


def main() -> int:
    checked, errors = check_tree()
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Verified {checked} delivered Markdown/PDF/DOCX pairs and their ALL_FILES copies.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
