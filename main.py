"""Kitchen perfumery notes, bottled as a single recipe card."""

import os

# The card is kept as separate steps so each stage of the
# blending, resting, and safety routine stays easy to scan.
RECIPE_STEPS = [
    "Inspired-by J'adore kitchen perfume, 30g batch (not the real perfume).",
    (
        "Weigh into a clean glass bottle: jojoba oil 18g, pear 1.5g, "
        "melon 1g, magnolia 1.5g, peach 1g, mandarin 1g, bergamot 1g, "
        "jasmine 2g, lily-of-the-valley 1g, tuberose 1g, freesia 1g "
        "(use diluted fragrance oils sold for skin)."
    ),
    "Add jojoba first, then each note, swirling gently after each; cap and label with date.",
    "Macerate 14 days in a dark cupboard, shaking once daily, then cure 7 more days before use.",
    "Patch-test a drop on the inner wrist and wait 24 hours; stop if irritated.",
    "Keep away from eyes, children and flames; do not ingest.",
]


def blend_recipe_card() -> str:
    """Join the steps in blending order into one recipe line."""
    return " ".join(step.strip() for step in RECIPE_STEPS if step.strip())


def main():
    out_dir = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as bottle:
        bottle.write(blend_recipe_card() + "\n")


if __name__ == "__main__":
    main()
