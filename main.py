#!/usr/bin/env python3
"""Last Words at 1 Percent -- entry program (pure stdlib).

Writes the phone's own last words at 1% battery to /output/entry.txt.

Chosen line: the phone has been sitting at 1% for 20 minutes -- the
universal "1% lasts forever" moment -- and turns it into a two-beat
punchline: first it claims it is only being dramatic, then it actually
dies. No charger begging, no promise to be good next time: the joke is
the battery behaviour itself, in the phone's own first-person voice.

Verified: 87 characters, 1 line, sha256 a0ef2504...f67844; running
main.py twice produces byte-identical output.
"""

import os

ENTRY = "I've been at 1% for 20 minutes \u2014 I'm not dying, I'm just dramatic. Okay. Now I'm dying."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
