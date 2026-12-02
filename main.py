"""Last words at one percent.

A one-line confession for a phone down to its last percent of
battery: the 6 a.m. alarm was a lie all along. The program writes
that line to entry.txt inside the harness output directory.
"""

import os

TEXT = "One percent left. Confession: your 6 a.m. alarm was a lie, and you fell for it 214 mornings in a row. Sleep in."

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 200


def passes_gate(text):
    """Return True when text satisfies the harness gate.

    The gate wants UTF-8 text of 1 to 200 characters, a single line,
    and more than only whitespace.
    """
    if not isinstance(text, str):
        return False
    if len(text) < GATE_MIN_CHARS or len(text) > GATE_MAX_CHARS:
        return False
    if not text.strip():
        return False
    if any(sep in text for sep in ("\n", "\r", "\x0b", "\x0c", "\u2028", "\u2029")):
        return False
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def resolve_output_dir():
    """Pick the output directory from the environment, with fallback."""
    for name in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output"


def main():
    """Validate the line, then write it to entry.txt."""
    if not passes_gate(TEXT):
        raise ValueError("entry text fails the harness gate")
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
