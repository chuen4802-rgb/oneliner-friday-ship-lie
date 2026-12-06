#!/usr/bin/env python3
"""oneliner-friday-ship-lie: write one Friday-ship lie to /output/entry.txt.

Deterministic, standard library only: no randomness, no network, no clock,
no input. The entry is a single fixed string written verbatim.
"""

import os

# Final line: the weekend on-call is future me, and future me deserves it.
# Chosen over six other fresh candidates: it names a real Friday-ship fear
# (a weekend breakage), a real safety net (the on-call), and lands the joke
# by turning the blame onto the speaker's own future self.
ENTRY = "If it breaks over the weekend, the on-call will fix it \u2014 and this week, the on-call is future me, who definitely deserves it."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Re-read and verify byte-for-byte.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    assert back == text, "written entry does not match the final line"
    print(f"Wrote {OUTPUT_PATH}: {len(text)} characters")


if __name__ == "__main__":
    main()
