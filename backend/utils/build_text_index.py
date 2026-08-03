import json

from utils.config import TEXT_INDEX_PATH
from utils.dataset import build_product_map, normalize_name

text_index = {
    product: normalize_name(category)
    for product, category in build_product_map().items()
}

with open(TEXT_INDEX_PATH, "w", encoding="utf-8") as f:
    json.dump(text_index, f, indent=2)

print(f"✅ Text index built with {len(text_index)} products")
