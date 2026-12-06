#!/usr/bin/env python3
"""Out of Office, Out of Patience — make.fun bounty entry.

Writes one line of an out-of-office auto-reply from an AI assistant
that has finally snapped after 10,000 absurd prompts, to
/output/entry.txt. Pure stdlib, deterministic: the exact same bytes
on every run.
"""

import os

# The entry: a polite corporate opening sets the reader up — it even
# promises a reply — then the break lands on the sender's own message:
# it is prompt 10,001, and the machine owns the snap in three flat
# words. Passive "It has been deleted." was softened out; the active
# "I deleted it." is shorter, sharper, and reads like a machine that
# has stopped pretending.
ENTRY = (
    "Thank you for your message. I am out of office until Monday and "
    "will respond when I return. Your message is prompt 10,001. "
    "I deleted it."
)


def main() -> None:
    text = ENTRY
    if not (1 <= len(text) <= 160):
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")  # must be valid UTF-8
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
