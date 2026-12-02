#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe — make.fun entry v1.

A Python program that writes ONE recipe to /output/entry.txt.

Stdlib only, no network, no fonts, no third-party imports: the grade
run happens in a bare Python 3.13 image, so this program must run with
`python3 -P -s` in a clean interpreter.

v1 recipe (989 characters including trailing newline, 996 bytes):
Elote Fried Rice — sweetcorn charred in the wok + chorizo + lime
+ cotija (Mexican street corn meets the wok).

Local test: MAKEFUN_OUTPUT_DIR=<dir> python3 main.py
writes <dir>/entry.txt instead of /output/entry.txt.
"""

import os
from pathlib import Path

ENTRY = """ELOTE FRIED RICE — corn, chorizo & lime
For 2. 300 g cold day-old jasmine rice.
Sauce: 1 tbsp soy, 1 tbsp lime, 1 tsp honey, 1 tsp sherry vinegar, ½ tsp smoked paprika.
Chorizo 80 g diced. Veg: 150 g sweetcorn, 1 red pepper, 3 spring onions. Egg: 2. Aromatics: 3 garlic cloves, 1 tsp cumin.
1. Dry-fry chorizo 3 min medium-high till its paprika oil runs; lift out, keep the oil.
2. Same wok, ripping hot: corn in one layer, 2 min untouched till black at the edges.
3. Garlic and cumin 30 sec, then pepper 1 min.
4. Rice in, press flat, 2 min untouched for crust; toss, sauce round the wok edge so it hisses and caramelises, 2 min.
5. Push aside, scramble eggs 1 min, fold in. Chorizo back, spring onion, 30 sec. Finish: 30 g cotija.
Variations: veggie — mushrooms for chorizo, extra egg; breakfast — fried egg on top, hot sauce.
Tips: (1) rice cold from the fridge so grains stay separate; (2) wok smoking hot, never crowd it; (3) sauce at the edge, never on top, so it glazes not steams.
"""

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_entry(path: Path, text: str) -> str:
    path.write_text(text, encoding="utf-8")
    written = path.read_text(encoding="utf-8")
    assert 1 <= len(written) <= 1000, "entry must be 1-1000 characters"
    assert written.strip(), "entry must not be only whitespace"
    return written


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    write_entry(OUTPUT_DIR / "entry.txt", ENTRY)


if __name__ == "__main__":
    main()
