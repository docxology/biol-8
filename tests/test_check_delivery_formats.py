"""Regression tests for the delivery-format content check."""

from __future__ import annotations

import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "docs"))

import check_delivery_formats as check  # noqa: E402

PAIR = "labs/lab-15_cardiopulmonary-system.md"


class DeliveryFormatCheckTests(unittest.TestCase):
    def setUp(self) -> None:
        self._temp = tempfile.TemporaryDirectory()
        self.root = Path(self._temp.name)
        (self.root / "labs").mkdir()
        (self.root / "ALL_FILES").mkdir()
        source = ROOT / PAIR
        delivered = source.with_suffix(".pdf")
        for path, destination in (
            (source, self.root / PAIR),
            (delivered, self.root / PAIR.replace(".md", ".pdf")),
            (delivered, self.root / "ALL_FILES" / delivered.name),
        ):
            shutil.copy2(path, destination)

    def tearDown(self) -> None:
        self._temp.cleanup()

    def test_current_tree_passes(self) -> None:
        _, errors = check.check_tree(self.root)
        self.assertEqual(errors, [])

    def test_deleted_sentence_is_detected(self) -> None:
        source = self.root / PAIR
        text = source.read_text(encoding="utf-8")
        sentence = (
            "Vital capacity is the absolute maximum amount of air you can exhale "
            "after taking the deepest possible breath."
        )
        self.assertIn(sentence, text)
        source.write_text(text.replace(sentence, ""), encoding="utf-8")
        _, errors = check.check_tree(self.root)
        self.assertTrue(any("stale text" in error for error in errors), errors)

    def test_changed_number_is_detected(self) -> None:
        source = self.root / PAIR
        text = source.read_text(encoding="utf-8")
        self.assertIn("30 seconds", text)
        source.write_text(text.replace("30 seconds", "31 seconds", 1), encoding="utf-8")
        _, errors = check.check_tree(self.root)
        self.assertTrue(any("missing source words" in error for error in errors), errors)


if __name__ == "__main__":
    unittest.main()
