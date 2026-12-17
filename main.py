"""Write the cold brew concentrate recipe to /output/entry.txt."""

import os

ENTRY = (
    "Stir 100g coarse-ground coffee into 800g cold water (1:8); steep 16h "
    "in fridge, strain. Dilute 1:1 with cold water. Secret: never squeeze "
    "the grounds—it forces out bitterness."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
