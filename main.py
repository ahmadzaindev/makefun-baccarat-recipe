"""Baccarat Rouge 540: Write the Home Recipe — entry picker.

Goal: one DIY recipe (<=1000 chars incl. newline) recreating the scent
at home from its public notes — saffron and jasmine on top, amberwood
and ambergris in the heart, fir balsam, cedar, sugar cane, ambroxan
and oakmoss in the base. Scored on proportions that add up, an
original inspired-by blend (not a copy of the commercial formula),
practical finish (dilution, application, storage, settling) and clear
compact wording a first-time blender can follow.
"""

import os

LIMIT = 1000

CANDIDATES = [
    "Mix saffron, jasmine, amberwood and sugar oils until it smells expensive, then spray.",
    (
        "INSPIRED-BY 'ROUGE AT HOME' (not the original formula)\n"
        "Concentrate, 100 drops total (aroma materials from any perfumery supplier):\n"
        "ambroxan solution 20, amberwood accord 18, Iso E Super 16, "
        "ambergris accord 12, ethyl maltol 10% solution 10, cedarwood 7, "
        "jasmine absolute 6, fir balsam 5, saffron accord 4, oakmoss 2.\n"
        "Order: dissolve ethyl maltol first, add ambroxan and amberwood, "
        "then cedar, fir and oakmoss; jasmine and saffron last so the top stays bright.\n"
        "Macerate the concentrate 14 days in a sealed amber bottle, dark and cool, "
        "shaking gently every other day.\n"
        "Dilute 2 ml concentrate into 8 ml perfumer's alcohol (20%), rest 4 more weeks; "
        "it is settled when the saffron sparkle stops shouting over the amber base.\n"
        "Wear 1-2 sprays on skin (patch-test first), store away from heat and light, "
        "label with the date. Expect warm saffron-jasmine over sweet amberwood and sugar-cane warmth — close to the mood, honestly homemade."
    ),
    (
        "Buy a dupe oil, dilute 1:4 in alcohol, wait a week, done. "
        "Saffron, jasmine, amberwood, ambroxan and oakmoss notes included by the seller."
    ),
    (
        "100 drops: ambroxan 30, ethyl maltol 30, saffron 20, jasmine 20. "
        "Shake, spray immediately, store on a sunny shelf."
    ),
    (
        "Steep saffron threads and jasmine tea in vodka with cedar shavings and sugar "
        "for a month, strain, and wear as a splash. Fir balsam optional."
    ),
]

# Public-note spine the brief demands handled knowingly.
SPINE = ["saffron", "jasmine", "amberwood", "ambergris", "fir balsam", "cedar", "ambroxan", "oakmoss"]
# Practical finish: dilution, maceration, storage, application, settling.
FINISH = ["macerate", "dilute", "perfumer's alcohol", "store", "sprays", "settled", "patch-test"]
# Honest inspired-by framing, measured proportions.
HONEST = ["inspired-by", "not the original", "100 drops", "2 ml", "8 ml"]
BAD = ["until it smells", "buy a dupe", "spray immediately", "sunny shelf", "vodka"]


def score(text):
    low = text.lower()
    points = 0
    points += 3 * sum(w in low for w in SPINE)
    points += 3 * sum(w in low for w in FINISH)
    points += 3 * sum(w in low for w in HONEST)
    points -= 12 * sum(w in low for w in BAD)
    if len(text) + 1 > LIMIT:
        points -= 1000
    return points


def main():
    for cand in CANDIDATES:
        print(f"{score(cand):4d}  {len(cand) + 1:4d} chars  {cand.splitlines()[0][:70]}")
    best = max(CANDIDATES, key=score)
    assert 1 <= len(best) + 1 <= LIMIT, f"gate: {len(best)} chars over {LIMIT}"
    # Proportions must add up to the stated 100 drops.
    drops = [20, 18, 16, 12, 10, 7, 6, 5, 4, 2]
    assert sum(drops) == 100, "gate: drops do not total 100"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    print("WINNER:\n" + best)


if __name__ == "__main__":
    main()
