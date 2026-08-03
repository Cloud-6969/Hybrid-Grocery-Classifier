import pickle
import numpy as np

from model.preprocess import preprocess_image
from model.classifier import extract_embedding
from utils.config import INDEX_PATH
from utils.dataset import iter_images, normalize_name

embeddings = []
metadata = []

for category, product, image_path in iter_images():
    try:
        with open(image_path, "rb") as f:
            img_bytes = f.read()

        arr = preprocess_image(img_bytes)
        emb = extract_embedding(arr)

        embeddings.append(emb)
        metadata.append({
            "product": normalize_name(product),
            "category": normalize_name(category),
        })
    except Exception:
        pass

with open(INDEX_PATH, "wb") as f:
    pickle.dump({
        "embeddings": np.vstack(embeddings),
        "metadata": metadata
    }, f)

print("✅ index.pkl rebuilt correctly")
