#!/usr/bin/env python3
"""Entry for make.fun bounty u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e.

Golden Salted-Egg Fried Rice.

A complete fried rice recipe that turns a plain bowl of cooked rice
into something seriously upgraded: exact amounts for the sauce, the
protein, the vegetables, the egg and the aromatics, timed cooking steps
with heat levels, two variation ideas and three tips for grains that
stay separate, smoky and never soggy.

The inventive hook is salted egg yolk mashed into butter: it coats
every grain in a rich golden glaze, while lap cheong (Chinese sausage)
adds sweet-savoury depth and the sauce is drizzled around the smoking
wok edge so it caramelises instead of soaking the rice.

This program writes that recipe to entry.txt inside MAKEFUN_OUTPUT_DIR
(or OUTPUT_DIR, or /output when neither is set). No network, no
randomness, no timestamps: running it twice writes identical bytes.
"""

import os
from pathlib import Path

RECIPE = (
    "GOLDEN SALTED-EGG FRIED RICE\n"
    "\n"
    "RICE: 3 cups cold day-old jasmine rice.\n"
    "SAUCE: 1 tbsp soy, 1 tbsp oyster sauce, 1 tsp Shaoxing, 1 tsp sesame oil, "
    "pinch sugar, pepper.\n"
    "PROTEIN: 2 lap cheong, diced; 1 salted egg yolk, mashed.\n"
    "VEG: 1/2 cup peas and carrots; 3 spring onions, sliced.\n"
    "EGG: 2 eggs, beaten. AROMATICS: 4 garlic, minced; 1 tsp ginger, grated.\n"
    "\n"
    "1. Smoking wok, 1 tbsp oil; fry lap cheong 1 min.\n"
    "2. Add garlic, ginger; fry 20 sec. Push aside; scramble eggs 30 sec "
    "into ribbons.\n"
    "3. Add rice; toss 2 min on high until grains crackle.\n"
    "4. Drizzle sauce round the hot wok edge; toss 1 min.\n"
    "5. Mash in yolk with 1 tbsp butter; toss 1 min until gold.\n"
    "6. Fold in veg, onions; toss 30 sec. Serve hot.\n"
    "\n"
    "VARIATIONS: Spam & kimchi: swap in diced Spam, add 1/4 cup kimchi. "
    "Breakfast: bacon, fried egg on top.\n"
    "\n"
    "TIPS: 1) Day-old cold rice only - warm rice clumps. "
    "2) Sauce round the wok edge, never on rice, so it smokes, not soaks. "
    "3) Wok ripping hot, rice spread thin, so every grain fries, none steams."
)


def output_dir() -> Path:
    """Prefer MAKEFUN_OUTPUT_DIR, then OUTPUT_DIR, then /output."""
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return Path(value)
    return Path("/output")


def main() -> None:
    # The gate requires 1 to 1000 characters of non-blank UTF-8 text.
    # Fail loudly here rather than ever submitting an invalid entry.
    text = RECIPE.strip()
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"recipe is {len(text)} characters, must be 1-1000")
    out = output_dir() / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
