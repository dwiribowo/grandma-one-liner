#!/usr/bin/env python3
"""Grandma's Funniest One-Liner entry.

Candidates considered (culled for predictable punchlines: hearing aids,
glasses-on-head, hidden cookies, fridge cake, cat gossip):
 1. I joined the family chat for baby photos and somehow became admin of
    your cousins' casserole custody war.
 2. Your grandfather fixed the Wi-Fi by unplugging it, so now the whole
    house is respecting his authority.
 3. I asked Siri for a soup recipe and she has called me 'chief' ever
    since, which feels earned.
 4. The church ladies think I nap after lunch; I'm actually undefeated
    at online bingo under a false name.
 5. Your cousin taught me emojis, and now every family argument ends
    because nobody can decode my reply.
 6. Grandpa says my meatloaf could stop a door; I told him that's why
    the burglars now knock politely.
 7. I only wanted one photo of the baby, but the family chat promoted
    me to judge of the casserole war.
 8. I beat your uncle at cards, took his good chair, and now Sunday
    dinner has a new government.
 9. I asked for help with my phone and now my wallpaper is a shirtless
    fireman named Chad.
10. Your mother thinks I need a hobby; I have one, it's knowing
    everyone's business before they do.
11. I told the group chat I was 'resting my eyes'; I was reading every
    message and taking notes for Christmas.
12. Grandpa hides from my book club because last time they voted him
    most likely to be murdered first.
13. I joined a dating app by accident and now three widowers are
    competing to fix my porch.
14. My bridge partner fakes a cough when she has good cards; I fake
    deafness when she explains them.
15. I only learned texting to see the baby, and now I'm the family
    court's only judge, jury, and casserole.
"""

import os

# Revision: the casserole-admin draft (105 chars) telegraphed its ending.
# Head-to-head, candidate 4 wins: church-lady respectability, a secret
# competitive streak with a specific record, and the alias as the final
# surprising token. "dear" keeps the grandma-text voice.
LINE = (
    "The church ladies think I nap after lunch, dear; I'm three months "
    "undefeated at online bingo as SexyGertie92."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
