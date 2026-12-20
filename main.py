"""One Packet, One Genius Upgrade: candidate draft and self-judging.

Judge criteria, in order: genuinely delicious to imagine, real and
practical for a home cook (one or two cheap steps), concrete sensory
detail, clear English, one sentence, at most 180 characters.

Candidates considered:
1. Egg yolk whisked in off the heat: silky and universally delicious,
   but the most obvious upgrade in the field.
2. Kewpie mayo whisked into the broth: a real tonkotsu-style hack,
   creamy and tangy, though mayo in soup can polarise.
3. Peanut butter tempered in a ladle of hot broth: transforms the bowl
   into dan dan territory, one cheap pantry spoonful, glossy and
   roasted-nut rich. Freshest transformation of the three.
4. Chili crisp: vivid red oil and crunch, but it garnishes more than
   it transforms the broth itself.
5. Miso butter: deep umami, but it is arguably two ingredients.
6. Garlic oil with golden chips: gorgeous aroma, less body.
7. American cheese, coconut milk, parmesan, kimchi juice, tahini,
   brown butter: all tasty, each either common, thinner, or less
   transformative than the peanut-butter tempering trick.

Pairwise verdict: peanut butter beats egg yolk on freshness and on
how completely it changes the bowl, while matching it on practicality
(one spoon, no extra cooking) and beating it on vivid detail (glossy,
creamy, roasted-peanut, clinging strands, dan dan). It beats Kewpie
on uncontroversial deliciousness and beats chili crisp on
transformation. The ladle-tempering step is the chef detail: it melts
the peanut butter smooth instead of leaving clumps.
"""

import os

LINE = (
    "Whisk a heaped spoonful of peanut butter into a ladle of steaming "
    "broth, then stir it back for a creamy, glossy, roasted-peanut sauce "
    "clinging to every strand like dan dan noodles."
)


def main():
    assert len(LINE) <= 180, len(LINE)
    assert LINE.count(".") == 1 and LINE.endswith(".")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(len(LINE), LINE)


if __name__ == "__main__":
    main()
