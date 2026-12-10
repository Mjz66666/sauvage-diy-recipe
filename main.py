"""Write the fixed Sauvage at Home recipe for the make.fun grader."""

import os
from pathlib import Path

# 699 characters before the trailing newline.
SAUVAGE_RECIPE = """Sauvage at Home — high-fidelity clone, percentages of the 10 g concentrate.
Calabrian bergamot 40% (4.0 g), lavender 25% (2.5 g), vanilla absolute 13% (1.3 g), Sichuan pepper 9% (0.9 g), star anise 7% (0.7 g), ambroxan 6% (0.6 g).
Weigh base first (ambroxan, vanilla), then heart (pepper, lavender, anise), then top (bergamot); stir to combine. Macerate 6 weeks in dark glass at room temperature, shaking twice a week. Dilute 10 g concentrate with 40 g perfumer's alcohol to 50 g at 20% (eau de parfum). Rest 1 week, filter, bottle.
Safety: patch-test on the inner arm, wait 24 hours; alcohol is flammable, keep away from flame and heat; mix in a ventilated room; store upright in a cool dark place."""


def validate(recipe: str) -> None:
    length = len(recipe)
    if not 1 <= length <= 1000:
        raise ValueError(f"Recipe must contain 1–1000 characters, got {length}")
    if not recipe.strip():
        raise ValueError("Recipe must contain non-whitespace text")


def write_entry(recipe: str, output_dir: Path) -> None:
    validate(recipe)
    os.makedirs(output_dir, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_bytes((recipe + "\n").encode("utf-8"))
    entry.chmod(0o644)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")).absolute()
    write_entry(SAUVAGE_RECIPE, output_dir)


if __name__ == "__main__":
    main()
