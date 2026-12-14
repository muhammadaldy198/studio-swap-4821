"""Checks for the entry text and main.py output."""
import importlib.util
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("main", HERE / "main.py")
main = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(main)
TEXT = main.ENTRY_TEXT
SLOTS = ["PRODUCT", "FINISH", "BACKGROUND", "LIGHTING", "ANGLE", "LENS", "STYLE"]


class EntryTest(unittest.TestCase):
    def test_length(self):
        self.assertTrue(1 <= len(TEXT) <= 780, len(TEXT))
        self.assertLessEqual(len(TEXT.encode("utf-8")), 780)
        self.assertLess(len(TEXT.split()), 120)

    def test_labeled_slots(self):
        formula = TEXT.split("EXAMPLE:")[0]
        for slot in SLOTS:
            self.assertIn("[" + slot, formula, slot)
        self.assertIn("swap only PRODUCT and FINISH", formula)


    def test_example_resolves_every_locked_slot(self):
        formula, example = TEXT.split("EXAMPLE:")
        self.assertTrue(example.strip())
        for chunk in formula.split("[")[1:]:
            if ":" not in chunk.split("]")[0]:
                continue  # PRODUCT and FINISH are the swap slots
            value = chunk.split(":", 1)[1].split("]")[0]
            for part in value.split(","):
                self.assertIn(part.strip(), example, part)

    def test_main_writes_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, OUTPUT_DIR=tmp)
            run = subprocess.run([sys.executable, str(HERE / "main.py")],
                                 env=env, capture_output=True, text=True, check=True)
            written = (Path(tmp) / "entry.txt").read_text(encoding="utf-8")
            self.assertEqual(written, TEXT)
            self.assertEqual(run.stdout.strip(), TEXT)


if __name__ == "__main__":
    unittest.main(verbosity=2)
