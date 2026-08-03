import pickle
import numpy as np
import os

INDEX_PATH = os.path.join(
    os.path.dirname(__file__),
    "index.pkl"
)

_INDEX = None


def _load_index():
    global _INDEX

    if _INDEX is None:
        if not os.path.isfile(INDEX_PATH):
            raise RuntimeError(
                f"Embedding index {INDEX_PATH!r} not found. "
                "Build it with `python -m model.build_index` before using image similarity search."
            )

        try:
            with open(INDEX_PATH, "rb") as f:
                data = pickle.load(f)
            _INDEX = (np.array(data["embeddings"]), data["metadata"])
        except (pickle.UnpicklingError, EOFError, KeyError, TypeError) as exc:
            raise RuntimeError(
                f"Embedding index {INDEX_PATH!r} is corrupt or has an unexpected format; rebuild it."
            ) from exc

    return _INDEX


def find_product(query_embedding):
    # query_embedding: (1280,)
    embeddings, metadata = _load_index()

    scores = embeddings @ query_embedding

    best_idx = int(np.argmax(scores))
    best_score = float(scores[best_idx])

    meta = metadata[best_idx]
    return meta["product"], meta["category"], best_score
