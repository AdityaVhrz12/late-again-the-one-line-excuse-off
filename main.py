"""Entrypoint for Late Again: The One-Line Excuse-Off."""

from __future__ import annotations

import os
from pathlib import Path

MAX_CHARS = 140
MIN_CHARS = 1
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"

EXCUSE = (
    "I'm late because I followed a guy out of traffic thinking he knew "
    "a shortcut, right into his own driveway."
)


def validate_excuse(text: str) -> str:
    """Ensure the excuse meets all gate and formatting requirements."""
    if not text or not text.strip():
        raise ValueError("Excuse must not be empty or whitespace-only.")
    if text != text.strip():
        raise ValueError("Excuse must not have leading or trailing whitespace.")
    if any(not ch.isprintable() for ch in text):
        raise ValueError("Excuse must contain only printable single-line characters.")
    char_count = len(text)
    if char_count < MIN_CHARS or char_count > MAX_CHARS:
        raise ValueError(
            f"Excuse must be between {MIN_CHARS} and {MAX_CHARS} characters (got {char_count})."
        )
    return text


def get_output_path() -> Path:
    """Resolve the destination path for the competition artifact."""
    base_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR))
    return base_dir / OUTPUT_FILENAME


def write_artifact(destination: Path, content: str) -> None:
    """Write UTF-8 text to destination with world-readable permissions."""
    os.umask(0o022)
    parent_missing = not destination.parent.exists()
    destination.parent.mkdir(parents=True, exist_ok=True)
    if parent_missing:
        try:
            os.chmod(destination.parent, 0o755)
        except OSError:
            pass
    payload = content.encode("utf-8")
    destination.write_bytes(payload)
    os.chmod(destination, 0o644)
    if destination.read_bytes() != payload:
        raise IOError(f"Written payload mismatch at {destination}.")


def main() -> None:
    excuse = validate_excuse(EXCUSE)
    destination = get_output_path()
    write_artifact(destination, excuse)


if __name__ == "__main__":
    main()
