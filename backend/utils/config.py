"""Shared paths and constants used across the backend."""

import os

BACKEND_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATASET_DIR = "dataset"
INDEX_PATH = os.path.join(BACKEND_DIR, "model", "index.pkl")
MODEL_PATH = os.path.join(BACKEND_DIR, "model", "grocery_classifier.h5")
TEXT_INDEX_PATH = os.path.join(BACKEND_DIR, "utils", "text_index.json")

IMAGE_EXTENSIONS = (".jpg", ".jpeg", ".png", ".webp")
IMAGE_SIZE = (224, 224)

STATIC_URL_PREFIX = "/static"
