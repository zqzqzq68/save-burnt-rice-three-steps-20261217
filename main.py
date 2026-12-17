#!/usr/bin/env python3
"""Save the Burnt Rice: a three-step kitchen rescue.

Writes exactly three short steps, in English, to /output/entry.txt.
The gate allows 1 to 280 characters, so the text is kept well inside
that limit and checked before it is written.
"""

import os

STEPS = [
    "1. Off heat, lid on over white bread, rest 5 min, no stirring; "
    "bread drinks the smoke.",
    "2. Spoon only pale rice into a warm bowl, a finger above the "
    "crust; pick out dark bits.",
    "3. Fluff with a fork, fold in butter and lemon zest, cover "
    "2 min, serve at once.",
]


def main():
    text = "\n".join(STEPS)
    assert len(STEPS) == 3, "exactly three steps"
    assert 1 <= len(text) <= 280, "entry must fit the 280-character gate"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(text)
    print("characters:", len(text))


if __name__ == "__main__":
    main()
