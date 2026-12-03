#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe — make.fun entry v2.

A Python program that writes ONE recipe to /output/entry.txt.

Stdlib only, no network, no fonts, no third-party imports: the grade
run happens in a bare Python 3.13 image, so this program must run with
`python3 -P -s` in a clean interpreter.

v2 recipe (993 characters including trailing newline, 1000 bytes):
Smoky Elote Fried Rice — chorizo & lime (smoky-savoury: fish sauce
for honey, corn as a charred accent, eggs scrambled in paprika oil).

Local test: MAKEFUN_OUTPUT_DIR=<dir> python3 main.py
writes <dir>/entry.txt instead of /output/entry.txt.
"""

import os
from pathlib import Path

ENTRY = """SMOKY ELOTE FRIED RICE — chorizo & lime
For 2. 300 g cold day-old jasmine rice.
Sauce: 1 tbsp soy, 1 tbsp lime, 1 tsp fish sauce, 1 tsp sherry, ½ tsp smoked paprika.
Chorizo 80 g diced. Veg: 100 g sweetcorn, 1 red pepper, 3 spring onions. Egg: 2. Aromatics: 3 garlic, 1 tsp cumin.
1. Dry-fry chorizo 3 min medium-high till paprika oil runs; lift out, keep oil.
2. Same wok, ripping hot: corn one layer, 2 min untouched till black-edged.
3. Garlic, cumin 30 sec, then pepper 1 min.
4. Rice in, press flat, 2 min untouched for crust; toss, sauce round the wok edge, it hisses, 2 min.
5. Push aside, scramble eggs 1 min in paprika oil, fold in. Chorizo back, spring onion, 30 sec. Finish: 30 g cotija, 1 tsp sesame oil.
Variations: veggie — mushrooms for chorizo, +1 egg; breakfast — egg on top, hot sauce.
Tips: (1) rice cold from the fridge, grains stay separate; (2) wait till the wok smokes, don't stir till you hear the crackle; (3) sauce at the edge, never on top, so it glazes not steams.
"""

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def ensure_output_dir() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def write_text_file(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8")


def write_entry(path: Path, text: str) -> str:
    write_text_file(path, text)
    written = path.read_text(encoding="utf-8")
    assert 1 <= len(written) <= 1000, "entry must be 1-1000 characters"
    assert written.strip(), "entry must not be only whitespace"
    return written


def main() -> None:
    ensure_output_dir()
    write_entry(OUTPUT_DIR / "entry.txt", ENTRY)


if __name__ == "__main__":
    main()
