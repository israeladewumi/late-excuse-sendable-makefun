"""Late-excuse entry for make.fun mini.

Writes one sendable excuse line to /output/entry.txt. The bounty
gate is a single line of 1-140 chars.

The line is a text a parent could actually send a boss: apology
and delay first, then the cause. A four-year-old hiding the left
shoe is concrete and believable; calling it a negotiation tactic
gives the toddler a strategy, and the dry concession at the end -
"honestly, he won" - is the voice of someone who searched anyway.
"""

from pathlib import Path

LINE = (
    "Sorry, running 15 late: my four-year-old hid my left shoe "
    "as a negotiation tactic, and honestly, he won."
)

OUTPUT_PATH = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 140


def validate(line):
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(line)}"
        )
    if not line.isascii():
        raise ValueError("entry must be plain ASCII")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    return line


def main():
    line = validate(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="ascii")
    written = OUTPUT_PATH.read_text(encoding="ascii")
    if written != line:
        raise RuntimeError("read-back check failed: file differs from entry")
    print(f"{line} ({len(line)} chars)")


if __name__ == "__main__":
    main()
