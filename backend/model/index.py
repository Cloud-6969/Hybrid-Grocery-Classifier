# model/index.py
import os, pickle
from model.embedder import get_embedding
from model.preprocess import preprocess_image

DATASET_DIR = "dataset"
INDEX = []

for category in os.listdir(DATASET_DIR):
    for product in os.listdir(f"{DATASET_DIR}/{category}"):
        path = f"{DATASET_DIR}/{category}/{product}"
        for img in os.listdir(path):
            with open(f"{path}/{img}", "rb") as f:
                emb = get_embedding(preprocess_image(f.read()))
                INDEX.append((emb, product, category))

with open("model/index.pkl", "wb") as f:
    pickle.dump(INDEX, f)
