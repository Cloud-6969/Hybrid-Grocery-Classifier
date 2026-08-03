import logging
import os
import pickle

import numpy as np

from model.preprocess import preprocess_image
from model.classifier import extract_embedding

DATASET_DIR = "dataset"
INDEX_PATH = "model/index.pkl"

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
logger = logging.getLogger("build_index")

if not os.path.isdir(DATASET_DIR):
    raise SystemExit(
        f"Dataset directory {os.path.abspath(DATASET_DIR)!r} not found. "
        "Run generate_dataset_structure.py and populate it before building the index."
    )

embeddings = []
metadata = []
failures = 0

for category in os.listdir(DATASET_DIR):
    cat_path = os.path.join(DATASET_DIR, category)
    if not os.path.isdir(cat_path):
        continue

    for product in os.listdir(cat_path):
        prod_path = os.path.join(cat_path, product)
        if not os.path.isdir(prod_path):
            continue

        for img in os.listdir(prod_path):
            try:
                with open(os.path.join(prod_path, img), "rb") as f:
                    img_bytes = f.read()

                arr = preprocess_image(img_bytes)
                emb = extract_embedding(arr)

                embeddings.append(emb)
                metadata.append({
                    "product": product.replace("_", " "),
                    "category": category.replace("_", " "),
                })
            except Exception:
                failures += 1
                logger.exception(
                    "Skipping %s: embedding extraction failed",
                    os.path.join(prod_path, img),
                )

if not embeddings:
    raise SystemExit(
        f"No embeddings could be extracted from {os.path.abspath(DATASET_DIR)!r} "
        f"({failures} image(s) failed); index not written."
    )

os.makedirs(os.path.dirname(INDEX_PATH), exist_ok=True)
with open(INDEX_PATH, "wb") as f:
    pickle.dump({
        "embeddings": np.vstack(embeddings),
        "metadata": metadata
    }, f)

logger.info("index.pkl rebuilt with %d embeddings (%d failed)", len(embeddings), failures)
