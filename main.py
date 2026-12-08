#!/usr/bin/env python3
"""Best AI Shorts Formula — Lock Hook, Caption & Retention (batch 54).

Writes the LOCK-2 formula to /output/entry.txt. Stdlib only, deterministic,
no network. Gate: entry must be 1-280 UTF-8 characters.

Formula map (brief's five judge criteria, in order):
  hook lock   -> "0-2s alarm 6:00 $41>$58, 'My AI farmed overnight--it broke.'"
                 + "Loop=what broke?" (frame, first line, open loop)
  caption     -> "Caps word-by-word bold low, yellow $+verbs"
                 (mode, font, placement, highlight rule)
  retention   -> "2-8s ...; 8-16s failure; 16-24s balance now; 24-30s next Q"
                 + "Re-hook 8,16" (beat map, re-hooks, loop-back ending)
  tool chain  -> "Kling 9:16/24, 11Labs, CapCut 1.2s" (exact settings)
  series      -> "Daily same alarm, new Q" (locks carried Short to Short)
Example applied: "I Let My AI Farm a Testnet While I Slept", 30 s faceless.
"""

import os

ENTRY = (
    "LOCK-2 0-2s alarm 6:00 $41>$58, 'My AI farmed overnight--it broke.' "
    "Loop=what broke? Caps word-by-word bold low, yellow $+verbs. "
    "2-8s 02:00/3:30/05:00; 8-16s failure; 16-24s balance now; "
    "24-30s next Q. Re-hook 8,16. Kling 9:16/24, 11Labs, CapCut 1.2s. "
    "Daily same alarm, new Q"
)

MAX_CHARS = 280


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars, gate is 1-280"
    assert text.strip() == text and text, "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
