"""Entry for make.fun's "The Midnight Toast Recipe Contest" bounty.

The recipe wins because the closing line gives it a midnight character the
other candidates lack: honey toast eaten over the sink at 1am like it owes
you money. One slice, four pantry ingredients, fast, and mouthwatering.
"""

import os

# The winning recipe, chosen from three scored candidates — see SCORECARD.md for the panel.
ENTRY = """Midnight Honey Toast: 1 slice bread, butter, honey, cinnamon. Toast the bread till golden. Butter it while hot, drizzle honey, dust cinnamon. Eat over the sink at 1am like it owes you money."""

OUTPUT_PATH = "/output/entry.txt"


def get_entry() -> str:
    """Return the winning recipe, byte for byte."""
    return ENTRY


def main() -> None:
    """Write the winning recipe to the output path."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(get_entry())


if __name__ == "__main__":
    main()
