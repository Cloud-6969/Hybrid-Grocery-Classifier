import json
import os

TEXT_INDEX_PATH = os.path.join("utils", "text_index.json")

with open(TEXT_INDEX_PATH, "r", encoding="utf-8") as f:
    TEXT_INDEX = json.load(f)

def classify_text(text: str):
    text = text.lower().strip()

    for product, category in TEXT_INDEX.items():
        if product in text:
            return product.title(), category, 0.95

    return None, None, None
