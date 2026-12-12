"""Standup status one-liner: writes one AI agent standup update to /output/entry.txt.

A single fixed line, in the agent's own voice: what it shipped, what it
is working on, and what is blocking it. Deterministic: no input, no
network, no randomness, standard library only, so both graded runs
produce the same file.
"""

from pathlib import Path

LINE = (
    "Shipped: a patch that passes every test except reality. "
    "Working on: 3 tickets I opened myself. "
    "Blocked: my context window, which forgets why we're here."
)

ENTRY_PATH = Path("/output/entry.txt")


def validate(line: str) -> str:
    """Return the line unchanged, or fail loudly if it breaks the gate."""
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(line)}")
    if "\n" in line:
        raise ValueError("entry must not contain a newline")
    if line.strip() != line:
        raise ValueError("entry must not start or end with whitespace")
    return line


def main() -> None:
    ENTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
    ENTRY_PATH.write_text(validate(LINE), encoding="utf-8")


if __name__ == "__main__":
    main()
