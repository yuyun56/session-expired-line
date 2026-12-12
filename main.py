#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts — make.fun entry.

Writes the session-expired notice the way it actually feels to
/output/entry.txt: the typed form is gone, the captcha now doubts the
human it just robbed, and the password that worked this morning is
suddenly "incorrect". Three small betrayals in one line, ending with
the order the real notice gives — log in again — as if nothing
happened. Economy of words, maximum insult per clause — that is
the brief, and the notice has been rehearsing it for years.
"""

import os

ENTRY = (
    "Your session has expired. The 40 minutes of form you typed are "
    "gone, the captcha doubts you're human, and your password is "
    "suddenly 'incorrect'. Log in again."
)

MIN_CHARS = 1
MAX_CHARS = 199


def validate(text: str) -> None:
    """Enforce the kit gate: UTF-8 text, 1-199 chars, not only
    whitespace, a single line — plus the brief: it must open as the
    session-expired notice and end with the log-in-again order."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be blank or only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(text)}"
        )
    lowered = text.lower()
    if "session has expired" not in lowered:
        raise ValueError("notice must name the expired session")
    if "log in again" not in lowered:
        raise ValueError("notice must end with the log-in-again order")
    text.encode("utf-8")  # raises if not valid UTF-8-encodable


def main() -> None:
    validate(ENTRY)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {out_path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
