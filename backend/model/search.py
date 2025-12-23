import pickle
import numpy as np
import os

INDEX_PATH = os.path.join(
    os.path.dirname(__file__),
    "index.pkl"
)

with open(INDEX_PATH, "rb") as f:
    data = pickle.load(f)

EMBEDDINGS = np.array(data["embeddings"])   # (N, 1280)
METADATA = data["metadata"]

def find_product(query_embedding):
    # query_embedding: (1280,)
    scores = EMBEDDINGS @ query_embedding

    best_idx = int(np.argmax(scores))
    best_score = float(scores[best_idx])

    meta = METADATA[best_idx]
    return meta["product"], meta["category"], best_score
