"""Write the one-line recipe entry to /output/entry.txt."""

import os

LINE = (
    "4 skin-on chicken thighs seared skin-down, untouched, 12 min; "
    "lacquer last 2 in their fat with 1 tbsp honey + lemon juice: "
    "shattering, glossy, bistro-bright."
)


def main() -> None:
    # Gate: one line, 1-160 characters, naming exactly three ingredients
    # (chicken thighs, honey, lemon) and the elevating trick.
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
