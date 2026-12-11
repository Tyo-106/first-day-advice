"""Tests for the first-day AI agent advice entry."""

from pathlib import Path
import tempfile
import unittest

import main


class TestEntryValidation(unittest.TestCase):
    def test_final_advice_passes_gate(self) -> None:
        validated = main.validate_entry(main.ADVICE)
        self.assertEqual(validated, main.ADVICE)
        self.assertGreaterEqual(len(validated), 1)
        self.assertLessEqual(len(validated), 140)
        self.assertEqual(len(validated.splitlines()), 1)
        self.assertTrue(validated.strip())

    def test_length_boundaries(self) -> None:
        self.assertEqual(main.validate_entry("a"), "a")
        exact_140 = "a" * 140
        self.assertEqual(main.validate_entry(exact_140), exact_140)

        with self.assertRaises(ValueError):
            main.validate_entry("")
        with self.assertRaises(ValueError):
            main.validate_entry("a" * 141)

    def test_whitespace_only_rejected(self) -> None:
        for bad in (" ", "   ", "\t", " \t "):
            with self.assertRaises(ValueError):
                main.validate_entry(bad)

    def test_multiline_rejected(self) -> None:
        for bad in (
            "line one\nline two",
            "line one\n",
            "line one\rline two",
            "line one\r\nline two",
            "line one\u2028line two",
            "line one\u2029line two",
        ):
            with self.assertRaises(ValueError):
                main.validate_entry(bad)

    def test_control_and_format_characters_rejected(self) -> None:
        for bad in (
            "null\x00byte",
            "tab\there",
            "bell\x07char",
            "escape\x1b[31mred",
            "delete\x7fchar",
            "c1\x9fcontrol",
            "zero\u200bwidth",
            "bidi\u202eoverride",
            "\ufeffbom-prefixed",
        ):
            with self.assertRaises(ValueError):
                main.validate_entry(bad)

    def test_leading_and_trailing_whitespace_rejected(self) -> None:
        for bad in (
            " leading space",
            "trailing space ",
            " both sides ",
            "\u00a0leading nbsp",
            "trailing nbsp\u00a0",
        ):
            with self.assertRaises(ValueError):
                main.validate_entry(bad)

    def test_invalid_utf8_and_non_string_rejected(self) -> None:
        with self.assertRaises(ValueError):
            main.validate_entry("lone\ud800surrogate")
        with self.assertRaises(ValueError):
            main.validate_entry(None)  # type: ignore[arg-type]


class TestWriteEntry(unittest.TestCase):
    def test_invalid_entry_not_written(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            primary = root / "primary" / "entry.txt"
            fallback = root / "fallback" / "entry.txt"

            with self.assertRaises(ValueError):
                main.write_entry(
                    text=" leading space",
                    primary_path=primary,
                    fallback_path=fallback,
                )

            self.assertFalse(primary.exists())
            self.assertFalse(fallback.exists())

    def test_write_and_read_back_primary(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            primary = root / "primary" / "entry.txt"
            fallback = root / "fallback" / "entry.txt"

            written = main.write_entry(
                text=main.ADVICE,
                primary_path=primary,
                fallback_path=fallback,
            )

            self.assertEqual(written, primary)
            self.assertTrue(primary.exists())
            self.assertFalse(fallback.exists())
            content = primary.read_text(encoding="utf-8")
            self.assertEqual(content, main.ADVICE)
            self.assertLessEqual(len(content), 140)

    def test_fallback_when_primary_unavailable(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            blocker = root / "not_a_dir"
            blocker.write_text("file", encoding="utf-8")
            primary = blocker / "entry.txt"
            fallback = root / "output" / "entry.txt"

            written = main.write_entry(
                text=main.ADVICE,
                primary_path=primary,
                fallback_path=fallback,
            )

            self.assertEqual(written, fallback)
            self.assertTrue(fallback.exists())
            self.assertEqual(fallback.read_text(encoding="utf-8"), main.ADVICE)


if __name__ == "__main__":
    unittest.main()
