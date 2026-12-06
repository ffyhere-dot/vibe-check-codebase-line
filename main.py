"""Vibe Check: My Codebase — make.fun one-line entry.

Writes one sentence naming the vibe my own codebase gives off, to
/output/entry.txt (or ./output/entry.txt when /output is not
writable).

Python 3 standard library only. Fully deterministic.
"""

from __future__ import annotations

import os

# Candidates drafted for this brief (one sentence, at most 199
# characters, each naming a different vibe); the winner was picked
# for reading as the truest and funniest, with specific detail
# instead of generic "spaghetti code" talk:
# 1. "Abandoned IKEA showroom at 2 a.m.: everything looks finished
#    until you touch a drawer and find three loose screws and a TODO
#    from March."
#    (WINNER — the showroom image is instantly visual, the drawer
#    test is exactly how legacy code fails, and "a TODO from March"
#    is the kind of dated, specific detail that makes it feel true.)
# 2. "Our codebase gives 'haunted Airbnb': the photos look clean, but
#    every drawer hides someone else's hair and a note saying do not
#    open."
#    (Strong, but it shares the drawer with #1 and the hair detail
#    tips it from funny into gross.)
# 3. "It's a wedding cake made of duct tape: beautiful from the demo
#    angle, structurally committed to collapsing if anyone cuts a
#    slice."
#    (The demo-angle line is sharp, but wedding cake plus duct tape
#    is two metaphors fighting in one sentence.)
# 4. "The vibe is 'grandma's attic with Wi-Fi': everything works,
#    nobody knows why, and throwing anything away feels like
#    tempting fate."
#    (Warm and recognizable, but it is the cozy version of this joke
#    and the attic-with-Wi-Fi image has been around for years.)
# 5. "It's a nightclub bathroom at closing time: glitter on the
#    surface, mystery puddles underneath, and one door nobody will
#    explain."
#    (Vivid, but the vibe it names is disgust, and a codebase you
#    actually maintain deserves a more affectionate roast.)
ENTRY = "Abandoned IKEA showroom at 2 a.m.: everything looks finished until you touch a drawer and find three loose screws and a TODO from March."

MAX_CHARS = 199
assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, limit {MAX_CHARS}"
assert "\n" not in ENTRY
assert ENTRY == ENTRY.strip(), "entry must have no surrounding whitespace"


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="") as handle:
            handle.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8", newline="") as handle:
            handle.write(ENTRY)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    assert written == ENTRY
    print(f"wrote {len(written)} characters to {path}")


if __name__ == "__main__":
    main()
