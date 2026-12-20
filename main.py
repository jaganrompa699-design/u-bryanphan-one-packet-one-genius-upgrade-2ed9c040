"""Golden Broth — make.fun entry.

Writes one sentence (at most 180 characters) naming the single best
upgrade that turns instant noodles into a restaurant-style bowl, to
/output/entry.txt. Deterministic, standard library only, no network.
"""

import os

LINE = (
    "Temper an egg yolk into the steaming broth off the heat and it "
    "turns glossy, golden, and silk-rich, coating every noodle like a "
    "restaurant sauce instead of flavored water."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
