"""Sauvage at Home: One DIY Recipe.

Writes one short DIY recipe recreating the Dior Sauvage scent at home
from its public notes to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
when set, for local validation). No network, no dependencies, deterministic.
"""

import os

RECIPE = (
    "HOME SAUVAGE, 30 ml at 20%. TOP: Calabrian bergamot 2 ml — the bright "
    "opening. HEART: Sichuan pepper 0.4 ml, lavender 1.2 ml, star anise "
    "0.3 ml — the peppered floral middle. BASE: ambroxan 0.3 g, vanilla "
    "absolute 0.4 g — the warm dry-down. Blend the concentrate in a 10 ml "
    "bottle: bergamot, then heart oils, then base, top with perfumer's "
    "alcohol to 6 ml, stir. Macerate 48 hours, sealed, dark, cool, shaking "
    "once daily. Dilute with perfumer's alcohol to 30 ml (20% EDT), rest a "
    "day, filter through coffee paper. Wear-test on paper, then skin. "
    "SAFETY: patch-test a drop on the inner arm for 24 hours; alcohol is "
    "flammable so keep flames away and open a window; store dark glass, "
    "cool, away from heat and children."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
