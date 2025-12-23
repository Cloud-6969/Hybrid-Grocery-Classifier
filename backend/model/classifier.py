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
# Load trained model
# -----------------------------
model = tf.keras.models.load_model(MODEL_PATH)

# -----------------------------
# Build EMBEDDING model properly
# -----------------------------
# We take output BEFORE the final classification Dense layer
embedding_model = tf.keras.Model(
    inputs=model.inputs,              # ✅ FIX IS HERE
    outputs=model.layers[-3].output   # GlobalAveragePooling output (1280)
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

# -----------------------------
# Category prediction
# -----------------------------
def predict_image(image_array: np.ndarray):
    preds = model.predict(image_array, verbose=0)[0]
    idx = int(np.argmax(preds))
    return CLASS_NAMES[idx], float(preds[idx])

# -----------------------------
# Embedding extraction (1280-d)
# -----------------------------
def extract_embedding(image_array: np.ndarray):
    embedding = embedding_model.predict(image_array, verbose=0)[0]
    return embedding / np.linalg.norm(embedding)
