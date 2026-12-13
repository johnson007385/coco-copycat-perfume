"""Write the Coco Mademoiselle-inspired DIY perfume recipe to /output/entry.txt."""

import os

# Revision: trimmed title/supply line to fit the 800-char gate with margin.
RECIPE = """Orange-Blossom Hour — a Coco Mademoiselle-inspired spray in 10 minutes

You need: a 30 ml spray bottle, 24 ml perfumer's alcohol (or 190-proof vodka),
3 ml distilled water, 1 tsp glycerin, and essential oils.

1. Add the base first: 12 drops patchouli, 8 vetiver, 10 vanilla,
   6 white musk fragrance oil. Swirl.
2. Add the heart: 14 drops May rose, 10 jasmine, 8 lychee fragrance oil.
3. Add the sparkle last: 16 drops Sicilian orange, 12 bergamot.
4. Pour in the alcohol, water and glycerin. Cap, shake 30 seconds.
5. Rest overnight, shake again, spray.

Building base-first keeps citrus on top like the first sip, lets the
rose-jasmine-lychee heart bloom next, and leaves the patchouli-vanilla-musk
base on skin all day — the original's arc, mixed with a spoon."""


def main() -> None:
    assert 1 <= len(RECIPE) <= 800, len(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")
    print(RECIPE)
    print(len(RECIPE), "chars")


if __name__ == "__main__":
    main()
