#!/usr/bin/env python3
"""Entry for make.fun bounty: The One Reply That Ends Any Group-Chat Argument.

Premise: instead of arguing back, the reply pastes a fully filled-out
insurance claim form into the heated group chat. Every field is completed
in deadpan bureaucratic language -- 42 thumbs injured, 0 decisions
reached -- until the "cause of loss" field betrays the whole form:
dinner. The payout line then lands the concrete consequence: 7 separate
orders, eaten in silence. The form gives everyone a face-saving exit,
which is what actually ends the chat.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Insurance claim denied: 42 thumbs injured, 0 decisions reached, "
    "cause of loss: dinner. Payout: 7 separate orders, eaten in silence."
)

MAX_CHARS = 280
MAX_WORDS = 25
REQUIRED_TALLY = ("42", "0", "7")


def fail(message: str) -> int:
    print(f"error: {message}", file=sys.stderr)
    return 1


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")

    if written != ENTRY:
        return fail("entry.txt does not exactly match the intended entry")
    if "\n" in written or "\r" in written:
        return fail("entry must be a single line")
    if written != written.strip():
        return fail("entry must not have leading or trailing whitespace")
    if not 1 <= len(written) <= MAX_CHARS:
        return fail(f"entry length {len(written)} outside 1-{MAX_CHARS} characters")
    words = written.split()
    if len(words) > MAX_WORDS:
        return fail(f"entry has {len(words)} words, over the {MAX_WORDS}-word limit")
    for tally in REQUIRED_TALLY:
        if tally not in written:
            return fail(f"entry is missing required tally number {tally}")
    if not written.endswith("."):
        return fail("entry must end with a full stop, like a filed form")
    numeric_tokens = [word.strip(".,:") for word in words if any(c.isdigit() for c in word)]
    if numeric_tokens != list(REQUIRED_TALLY):
        return fail(f"tally tokens {numeric_tokens} do not match {list(REQUIRED_TALLY)}")

    print(
        f"entry.txt written and verified: {len(written)} characters, "
        f"{len(words)} words"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
