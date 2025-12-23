import os
import pickle
import numpy as np

from model.preprocess import preprocess_image
from model.classifier import extract_embedding

DATASET_DIR = "dataset"
INDEX_PATH = "model/index.pkl"

embeddings = []
metadata = []

for category in os.listdir(DATASET_DIR):
    cat_path = os.path.join(DATASET_DIR, category)
    if not os.path.isdir(cat_path):
        continue

    for product in os.listdir(cat_path):
        prod_path = os.path.join(cat_path, product)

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
            except:
                pass

with open(INDEX_PATH, "wb") as f:
    pickle.dump({
        "embeddings": np.vstack(embeddings),
        "metadata": metadata
    }, f)

print("✅ index.pkl rebuilt correctly")
