import os
import numpy as np
import tensorflow as tf

# -----------------------------
# Paths
# -----------------------------
MODEL_PATH = os.path.join(
    os.path.dirname(__file__),
    "grocery_classifier.h5"
)

# -----------------------------
# Class labels (same as training)
# -----------------------------
CLASS_NAMES = [
    "Bakery_Items",
    "Beverages",
    "Cereals_Grains",
    "Dairy_Eggs",
    "Frozen_Foods",
    "Fruits",
    "Packaged_Foods",
    "Snacks_Biscuits",
    "Spices_Condiments",
    "Vegetables",
]

_MODEL = None
_EMBEDDING_MODEL = None


def _load_models():
    """Load the trained classifier and derive the embedding model from it."""
    global _MODEL, _EMBEDDING_MODEL

    if _MODEL is None:
        if not os.path.isfile(MODEL_PATH):
            raise RuntimeError(
                f"Trained model {MODEL_PATH!r} not found. "
                "Train it with `python -m model.train_model` before classifying images."
            )

        try:
            _MODEL = tf.keras.models.load_model(MODEL_PATH)
        except Exception as exc:
            raise RuntimeError(
                f"Trained model {MODEL_PATH!r} could not be loaded: {exc}"
            ) from exc

        # Embedding output is taken BEFORE the final classification Dense layer
        # (GlobalAveragePooling output, 1280-d).
        _EMBEDDING_MODEL = tf.keras.Model(
            inputs=_MODEL.inputs,
            outputs=_MODEL.layers[-3].output
        )

    return _MODEL, _EMBEDDING_MODEL


# -----------------------------
# Category prediction
# -----------------------------
def predict_image(image_array: np.ndarray):
    model, _ = _load_models()
    preds = model.predict(image_array, verbose=0)[0]
    idx = int(np.argmax(preds))
    return CLASS_NAMES[idx], float(preds[idx])


# -----------------------------
# Embedding extraction (1280-d)
# -----------------------------
def extract_embedding(image_array: np.ndarray):
    _, embedding_model = _load_models()
    embedding = embedding_model.predict(image_array, verbose=0)[0]

    norm = np.linalg.norm(embedding)
    if norm == 0:
        raise ValueError("Embedding has zero norm and cannot be normalised")

    return embedding / norm
