# model/index.py
import os, pickle
from model.embedder import embed
from model.preprocess import preprocess_image

DATASET_DIR = "dataset"
INDEX = []

if not os.path.isdir(DATASET_DIR):
    raise SystemExit(
        f"Dataset directory {os.path.abspath(DATASET_DIR)!r} not found. "
        "Run generate_dataset_structure.py and populate it before building the index."
    )

for category in os.listdir(DATASET_DIR):
    cat_path = os.path.join(DATASET_DIR, category)
    if not os.path.isdir(cat_path):
        continue

    for product in os.listdir(cat_path):
        path = os.path.join(cat_path, product)
        if not os.path.isdir(path):
            continue

        for img in os.listdir(path):
            with open(os.path.join(path, img), "rb") as f:
                emb = embed(preprocess_image(f.read()))
                INDEX.append((emb, product, category))

with open("model/index.pkl", "wb") as f:
    pickle.dump(INDEX, f)
