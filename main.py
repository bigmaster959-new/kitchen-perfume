"""Kitchen Perfumery: an inspired-by La Vie Est Belle recipe.

The gate allows 800 characters, so the recipe has to be a
working card, not an essay. Every public note must appear,
every ingredient needs grams a kitchen scale can weigh, the
steps must run in order, and the patch test closes it.

First draft, thinking in percentages of a 30 g bottle:
- 85% perfumer's alcohol, 15% scent oils: strong enough to
  smell like perfume, dilute enough for a first blend.
- Top gets 1.2 g, heart 1.8 g, base 1.5 g, so the sweet
  base supports the flowers instead of burying them.
- Iris leads the heart because powder is the signature;
  patchouli and tonka stay small because both shout.

Amounts a 0.1 g scale can actually register:
- blackcurrant 0.6, pear 0.6 (bright, juicy opening)
- iris 0.7, jasmine 0.6, orange blossom 0.5 (powdery heart)
- praline 0.6, vanilla 0.4, patchouli 0.3, tonka 0.2
- scent oils total 4.5 g; alcohol 25.5 g; bottle 30.0 g.
The sums are checked in code below, not just claimed.

Order of work for a first-timer:
base oils first, then heart, then top, into the alcohol;
shake, macerate two weeks in the dark, rest, filter only
if cloudy, label. The patch test is the last word, with
no medical advice after it.

Revision: the first card ran 850 characters, so the intro
and steps were tightened without dropping a note or a gram.
A second pass says plainly that every note is a fragrance
oil — nobody should weigh 0.6 g of actual pear — and the
wording was trimmed again to stay under the cap.
"""

import os
import sys

RECIPE = (
    "Kitchen Perfumery — inspired by La Vie Est Belle "
    "(original blend, not the proprietary formula). "
    "Makes 30.0 g; weigh on a 0.1 g scale into a glass "
    "bottle.\n"
    "Perfumer's alcohol (cosmetic ethanol) 25.5 g.\n"
    "All notes are fragrance oils. Top: blackcurrant 0.6 g, "
    "pear 0.6 g. Heart: iris 0.7 g, jasmine 0.6 g, "
    "orange blossom 0.5 g. Base: praline 0.6 g, vanilla "
    "0.4 g, patchouli 0.3 g, tonka bean 0.2 g. "
    "(Scent total 4.5 g.)\n"
    "1) Add base, then heart, then top oils to the alcohol. "
    "2) Cap; shake 30 seconds. "
    "3) Macerate 14 days in a cool dark cupboard, shaking "
    "daily for week one. "
    "4) Rest 2 days; if cloudy, chill overnight and "
    "coffee-filter into a spray bottle. Label with date "
    "and ingredients.\n"
    "Patch test: dab some on your inner elbow, wait "
    "24 hours, and do not use it if it itches, burns or "
    "reddens."
)

LIMIT = 800
TARGET = "/output/entry.txt"
NOTES = [
    "blackcurrant", "pear", "iris", "jasmine",
    "orange blossom", "praline", "vanilla",
    "patchouli", "tonka bean",
]
OILS = [0.6, 0.6, 0.7, 0.6, 0.5, 0.6, 0.4, 0.3, 0.2]
ALCOHOL = 25.5


def validate(text):
    if not text.strip():
        raise ValueError("the recipe came out blank")
    if len(text) > LIMIT:
        raise ValueError(f"{len(text)} characters; cap is {LIMIT}")
    lowered = text.lower()
    for note in NOTES:
        if note not in lowered:
            raise ValueError(f"missing public note: {note}")
    if abs(sum(OILS) - 4.5) > 1e-9:
        raise ValueError("scent oils do not total 4.5 g")
    if abs(sum(OILS) + ALCOHOL - 30.0) > 1e-9:
        raise ValueError("the bottle does not total 30.0 g")
    if "patch test" not in lowered:
        raise ValueError("no patch-test note")
    text.encode("utf-8")


def main():
    validate(RECIPE)
    folder = os.path.dirname(TARGET)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(TARGET, "w", encoding="utf-8") as handle:
        handle.write(RECIPE)
    with open(TARGET, encoding="utf-8") as handle:
        landed = handle.read()
    if landed != RECIPE:
        raise ValueError("what landed on disk is not the recipe")
    validate(landed)
    print(f"{TARGET}: {len(landed)} of {LIMIT} characters")
    print(landed)


if __name__ == "__main__":
    try:
        main()
    except ValueError as problem:
        print(f"bad entry: {problem}", file=sys.stderr)
        raise SystemExit(1)
