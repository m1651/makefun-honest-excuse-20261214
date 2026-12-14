"""The Honest Excuse.

Writes a single line to /output/entry.txt: the excuse given to a boss
for missing a deadline, honest enough that it might actually work.

The line confesses the real, recognisable failure mode -- avoiding a
small task, then avoiding admitting the avoidance -- and lands on the
lie everyone has told in a status update, rather than blaming traffic,
tools, or anyone else.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280


def excuse() -> str:
    """Return the one-line excuse, kept well inside the 280-char gate."""
    line = (
        "Honestly, I spent three days avoiding a twenty-minute task, "
        "then today avoiding admitting it — so 'almost done' was less "
        "a status update than a cry for help."
    )
    return validate(line)


def validate(line: str) -> str:
    """Normalise whitespace and enforce the one-line output contract.

    Raises ValueError instead of using ``assert`` so the checks still
    run when Python is invoked with ``-O``.
    """
    # Collapse any run of whitespace (including newlines) to one space,
    # so the result can never accidentally span multiple lines.
    cleaned = " ".join(line.split())
    if not cleaned:
        raise ValueError("excuse must not be empty")
    if not 1 <= len(cleaned) <= MAX_CHARS:
        raise ValueError(
            f"excuse must be 1-{MAX_CHARS} characters, got {len(cleaned)}"
        )
    # Fail here, not at write time, if the text is not encodable.
    cleaned.encode("utf-8")
    return cleaned


def main() -> None:
    """Create /output if needed and write the excuse as UTF-8 text."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(excuse())


if __name__ == "__main__":
    main()
