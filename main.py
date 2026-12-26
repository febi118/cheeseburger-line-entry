"""One-Line Cheeseburger Recipe (max 160 characters).

Candidates weighed on the judge's order: classic resemblance first,
then tastiness, followability, and vivid wording.
A) Gourmet version with brioche, cheddar, bacon and aioli: tasty, but
   breaks the classic fast-food resemblance the judge ranks highest.
B) Plain list of bun, patty, cheese, pickles, onion, ketchup, mustard:
   perfectly classic, yet reads like a shopping list, not a recipe,
   and gives no amounts or cooking order.
C) Butter-toasted soft bun, a 45g beef ball smashed thin and salted,
   seared 60s a side, American cheese melted over it, finished with
   pickles, diced onion, ketchup and mustard: every classic element,
   concrete amount and timing, cooking order squeezed into one line,
   and words (butter-toast, smash, sear, melt) that sound like eating.
   Winner.
D) Double patty with extra cheese: richer, but that is a double
   cheeseburger, not the single classic being judged.
"""

import os

ENTRY = (
    "Butter-toast a soft bun; smash a 45g beef ball thin, salt it, "
    "sear 60s a side, melt American cheese over it, add tangy pickles, "
    "diced onion, ketchup, mustard."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
