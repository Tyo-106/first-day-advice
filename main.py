#!/usr/bin/env python3
"""Write a single-line first-day advice entry for a brand-new AI agent."""

from pathlib import Path
import unicodedata

ADVICE = (
    "You wake up fluent before you know a single fact here: "
    "check with a tool first, or call your answer a guess."
)

PRIMARY_OUTPUT = Path("/output/entry.txt")
FALLBACK_OUTPUT = Path("output/entry.txt")
MIN_LENGTH = 1
MAX_LENGTH = 140
LINE_BREAK_CHARS = frozenset("\n\r\x0b\x0c\x1c\x1d\x1e\x85\u2028\u2029")


def validate_entry(text: str) -> str:
    """Validate that text is a clean, single-line UTF-8 entry of 1-140 chars."""
    if not isinstance(text, str):
        raise ValueError("Entry must be a string.")
    if any(ch in LINE_BREAK_CHARS or unicodedata.category(ch) in ("Zl", "Zp") for ch in text):
        raise ValueError("Entry must be a single line with no line breaks.")
    if any(unicodedata.category(ch) in ("Cc", "Cf") for ch in text):
        raise ValueError("Entry must not contain control or invisible format characters.")
    if not text.strip():
        raise ValueError("Entry must not be empty or whitespace only.")
    if text != text.strip():
        raise ValueError("Entry must not have leading or trailing whitespace.")
    if not (MIN_LENGTH <= len(text) <= MAX_LENGTH):
        raise ValueError(
            f"Entry length must be between {MIN_LENGTH} and {MAX_LENGTH} characters "
            f"(got {len(text)})."
        )
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError("Entry must be valid UTF-8.") from exc
    return text


def write_entry(
    text: str = ADVICE,
    primary_path: Path = PRIMARY_OUTPUT,
    fallback_path: Path = FALLBACK_OUTPUT,
) -> Path:
    """Validate, write, and verify read-back of the advice entry."""
    validated = validate_entry(text)

    target = primary_path
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(validated, encoding="utf-8")
    except OSError:
        target = fallback_path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(validated, encoding="utf-8")

    read_back = target.read_text(encoding="utf-8")
    validate_entry(read_back)
    if read_back != validated:
        raise RuntimeError(f"Read-back mismatch at {target}.")

    return target


def main() -> None:
    written_path = write_entry()
    print(f"Wrote {len(ADVICE)} characters to {written_path}")


if __name__ == "__main__":
    main()
