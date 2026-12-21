"""Entry program: one line calling AI stocks over Bitcoin.

The bounty gate reads /output/entry.txt, so this script writes the
line there, one line, UTF-8.
"""

from pathlib import Path

LINE = (
    "AI stocks will outperform Bitcoin over the next 12 months: one "
    "side sells the picks in a gold rush, the other just is the "
    "gold, waiting for a bid."
)


MAX_CHARS = 180


def validate(text: str) -> str:
    """Return text unchanged if it satisfies the bounty gate.

    The gate allows 1..180 characters, so check that here: a future
    edit that lengthens the line fails locally instead of at grading
    time. The line must also name both sides of the call, as the
    judge brief requires.
    """
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("line length outside the gate's 1..180 window")
    if "AI stocks" not in text or "Bitcoin" not in text:
        raise ValueError("line must name both AI stocks and Bitcoin")
    if "\n" in text or text != text.strip():
        raise ValueError("line must be a single trimmed line")
    return text


def main() -> None:
    try:
        out_dir = Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
    except OSError:
        # Local manual run where /output is not writable.
        target = Path("entry.txt")
    target.write_text(validate(LINE) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
