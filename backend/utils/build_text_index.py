import os
import json

DATASET_DIR = "dataset"
OUTPUT_PATH = "utils/text_index.json"

if not os.path.isdir(DATASET_DIR):
    raise SystemExit(
        f"Dataset directory {os.path.abspath(DATASET_DIR)!r} not found. "
        "Run generate_dataset_structure.py before building the text index."
    )

text_index = {}

for category in os.listdir(DATASET_DIR):
    cat_path = os.path.join(DATASET_DIR, category)
    if not os.path.isdir(cat_path):
        continue

    for product in os.listdir(cat_path):
        product_clean = product.replace("_", " ").lower()
        text_index[product_clean] = category.replace("_", " ")

os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
    json.dump(text_index, f, indent=2)

print(f"✅ Text index built with {len(text_index)} products")
