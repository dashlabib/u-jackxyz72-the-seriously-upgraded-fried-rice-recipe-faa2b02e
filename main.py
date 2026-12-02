"""Smoky Brown-Butter Chilli-Crunch Fried Rice — make.fun entry.

Writes one complete fried rice recipe to /output/entry.txt for
u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e
("The Seriously Upgraded Fried Rice Recipe").

The gate: /output/entry.txt must be UTF-8 text of 1 to 1000
characters, not only white space. The recipe below is under 1000
characters: exact sauce, protein, vegetables, egg and aromatics,
step-by-step cooking with times and heat, two variation ideas and
three tips for grains that stay separate, smoky and never soggy.

The upgrade: brown butter + gochujang-honey sauce + chilli crisp,
and the wok-hei press — rice held flat and still against a smoking
wok so the bottom chars instead of steaming.

Deterministic, stdlib-only, no network. Run:
    python3 main.py [--out PATH] [--self-test]
"""

import argparse
import os
import sys

RECIPE = """Smoky Brown-Butter Chilli-Crunch Fried Rice

Start with 2 cups cold day-old rice, never fresh. Heat 1 tbsp oil in a smoking-hot wok. Fry 120 g diced lap cheong 2 min till crisp. Push aside; scramble 2 eggs 30 sec into ribbons, set aside. Brown 2 tbsp butter, 1 min. Stir in 3 garlic cloves, 1 tbsp ginger, 3 spring-onion whites, 30 sec. Add rice, press flat, leave 90 sec to char: wok hei. Toss. Sauce, mixed first: 1 tbsp soy, 1 tbsp oyster, 1 tsp gochujang, 1 tsp honey, 1 tsp Shaoxing, 1/2 tsp sesame oil. Pour over, toss 1 min. Fold in 1/2 cup charred sweetcorn, 1/2 cup peas, the eggs; cook 1 min. Finish with 1 tbsp chilli crisp and the greens.

Variations: (1) Char siu + 1/2 cup charred pineapple, not lap cheong. (2) 150 g king oyster mushrooms + 1 tbsp white miso, not meat and soy.

Tips: (1) Fridge-cold day-old rice keeps grains separate. (2) A smoking wok, rice pressed still 90 sec, builds smoky char. (3) Sauce tossed fast on screaming heat — wet rice steams and turns soggy."""

# Gate limits from the competition rules.
MIN_CHARS = 1
MAX_CHARS = 1000

DEFAULT_OUT = "/output/entry.txt"


def validate(text: str) -> None:
    """Enforce the gate: 1-1000 UTF-8 characters, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    text.encode("utf-8")  # raises UnicodeEncodeError on bad text
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(text)} characters, gate needs {MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")


def write_entry(path: str) -> str:
    validate(RECIPE)
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    return RECIPE


def self_test() -> int:
    """Determinism + gate checks, including negative cases."""
    import tempfile

    validate(RECIPE)
    with tempfile.TemporaryDirectory() as tmp:
        first = os.path.join(tmp, "a", "entry.txt")
        second = os.path.join(tmp, "b", "entry.txt")
        write_entry(first)
        write_entry(second)
        with open(first, "rb") as f:
            a = f.read()
        with open(second, "rb") as f:
            b = f.read()
        assert a == b, "runs differ: not deterministic"
        assert a.decode("utf-8") == RECIPE, "written bytes differ from RECIPE"
        assert 1 <= len(RECIPE) <= 1000, "gate length violated"
        assert RECIPE.strip(), "entry is blank"
    # Negative cases: the guard must refuse out-of-gate text.
    for bad in ("", "   \n\t  ", "x" * 1001):
        try:
            validate(bad)
        except ValueError:
            pass
        else:
            raise AssertionError(f"validate() accepted out-of-gate text: {bad[:20]!r}")
    print(f"self-test ok: {len(RECIPE)} chars, deterministic, gate enforced")
    return 0


def default_out() -> str:
    """Where the grader wants the entry: $MAKEFUN_OUTPUT_DIR/entry.txt."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "MAKEFUN_OUTPUT", ""
    )
    if out_dir.endswith("entry.txt"):
        return out_dir
    return os.path.join(out_dir or "/output", "entry.txt")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Write the fried rice recipe entry.")
    parser.add_argument(
        "--out",
        default=None,
        help="where to write entry.txt (default: $MAKEFUN_OUTPUT_DIR/entry.txt)",
    )
    parser.add_argument("--self-test", action="store_true", help="run checks and exit")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test()
    out = args.out or default_out()
    write_entry(out)
    print(f"wrote {out} ({len(RECIPE)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
