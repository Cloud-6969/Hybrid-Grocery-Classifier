import os

DATASET_DIR = "dataset"

PRODUCT_MAP = {}

for category in os.listdir(DATASET_DIR):
    cat_path = os.path.join(DATASET_DIR, category)
    if os.path.isdir(cat_path):
        for product in os.listdir(cat_path):
            PRODUCT_MAP[product.lower().replace("_", " ")] = category

def lookup_product(text):
    for product, category in PRODUCT_MAP.items():
        if product in text:
            return product.title(), category, 0.90
    return None, None, None
