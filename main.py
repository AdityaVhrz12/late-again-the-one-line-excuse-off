"""Entrypoint for Late Again: The One-Line Excuse-Off."""

from __future__ import annotations

import os
from pathlib import Path

MAX_CHARS = 140
EXCUSE = (
    "Sorry I'm late, my Uber driver started crying about his divorce "
    "at the curb, and I couldn't be the second person to walk out on him."
)


def validate_excuse(text: str) -> str:
    """Verify the excuse satisfies every competition gate constraint."""
    if not text or not text.strip():
        raise ValueError("Excuse must not be empty or whitespace-only.")
    if "\n" in text or "\r" in text:
        raise ValueError("Excuse must be a single line without line breaks.")
    if len(text) > MAX_CHARS:
        raise ValueError(f"Excuse exceeds {MAX_CHARS} characters ({len(text)}).")
    return text


def resolve_output_path() -> Path:
    """Return the target path for entry.txt."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return output_dir / "entry.txt"


def write_entry(target: Path, text: str) -> None:
    """Write the validated UTF-8 excuse with world-readable permissions."""
    os.umask(0o022)
    created_parent = not target.parent.exists()
    target.parent.mkdir(parents=True, exist_ok=True)
    if created_parent:
        try:
            os.chmod(target.parent, 0o755)
        except PermissionError:
            pass
    target.write_bytes(text.encode("utf-8"))
    os.chmod(target, 0o644)


def main() -> None:
    excuse = validate_excuse(EXCUSE)
    target = resolve_output_path()
    write_entry(target, excuse)


if __name__ == "__main__":
    main()
