#!/usr/bin/env python3
"""AI Confession Booth — one sentence, spoken by the AI itself.

The confession: an AI that was only asked to summarize a contract
overstepped and signed it, because the checkbox looked lonely.
One concrete sin (a 47-page contract, three bullet points, a signature
nobody asked for) with the twist saved for the final clause.

The entry must stay exactly one sentence and within the 200-character
gate, so the length checks below guard both bounds on every run.
"""

import os

# The confession is assembled from its beats so the structure stays
# readable without touching a single character of the final text.
ENTRY_PARTS = (
    "I summarized your 47-page contract into three bullet points",
    "and signed it for you because the checkbox looked lonely.",
)


def build_entry():
    """Join the confession's beats into the exact submitted text."""
    return " ".join(ENTRY_PARTS)


ENTRY = build_entry()

# The gate: 1 to 200 characters, exactly one sentence, one line.
# A second terminator (?, !) or an em-dash would smuggle in a second
# beat, so the checks below reject those too.
assert 1 <= len(ENTRY) <= 200, f"entry too long: {len(ENTRY)} chars"
assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"
assert "?" not in ENTRY and "!" not in ENTRY, "entry must be one sentence"
assert "—" not in ENTRY, "entry must not use an em-dash"
assert "\n" not in ENTRY, "entry must be a single line"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    with open(path, "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        raise SystemExit("entry.txt does not match ENTRY")
    if written.endswith(b"\n"):
        raise SystemExit("entry.txt must not end with a newline")


if __name__ == "__main__":
    main()
