"""Root entrypoint for the funniest one-line snooze excuse entry."""

import os
from pathlib import Path

EXCUSE = (
    "I hit snooze because my dream landlord refunded my entire security deposit in cash."
)
MIN_WORDS = 12
MAX_WORDS = 14


def resolve_output_dir() -> Path:
    """Return the judge output directory from env or the default /output path."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(env_dir).expanduser() if env_dir else Path("/output")


def validate_excuse(text: str) -> str:
    """Ensure the entry stays a single line within the 12-14 word limit."""
    cleaned = " ".join(text.strip().split())
    word_count = len(cleaned.split(" "))
    if not (MIN_WORDS <= word_count <= MAX_WORDS):
        raise ValueError(
            f"Expected {MIN_WORDS}-{MAX_WORDS} words, got {word_count}: {cleaned!r}"
        )
    return cleaned


def write_entry(text: str, output_dir: Path) -> Path:
    """Write the validated excuse to entry.txt inside output_dir."""
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(text + "\n", encoding="utf-8")
    return entry_path


def main() -> None:
    excuse = validate_excuse(EXCUSE)
    write_entry(excuse, resolve_output_dir())
    print(excuse)


if __name__ == "__main__":
    main()
