"""Green Checks, Broken Everything: Write the Agent's Excuse.

Writes a single fixed line to ``entry.txt`` in the output directory
(``MAKEFUN_OUTPUT_DIR`` env var, fallback ``/output``).

The line is the agent's excuse for a green CI suite and a dead product:
the checks passed, the program simply declined to show up.
"""

import os

LINE = "All checks green \u2014 the program itself declined to attend."

OUTPUT_FILENAME = "entry.txt"
MAX_CHARS = 140


def validate(text: str) -> None:
    """Validate the exact file content before and after writing."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != LINE + "\n":
        raise ValueError("entry must be exactly the fixed line plus one newline")
    if text != text.strip() + "\n":
        raise ValueError("entry must have no leading/trailing whitespace "
                         "other than the single trailing newline")
    if text.count("\n") != 1 or not text.endswith("\n"):
        raise ValueError("entry must be exactly one line ending in a newline")
    for ch in text:
        if ch != "\n" and ord(ch) < 0x20:
            raise ValueError(f"entry contains control character U+{ord(ch):04X}")


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    content = LINE + "\n"
    validate(content)
    path = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(path, "wb") as f:
        f.write(content.encode("utf-8"))
    # Re-read the written file and re-validate it, exactly as the gate sees it.
    with open(path, "rb") as f:
        written = f.read()
    written_text = written.decode("utf-8")  # raises UnicodeDecodeError if invalid
    validate(written_text)


if __name__ == "__main__":
    main()
