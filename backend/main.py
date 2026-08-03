from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

import os
import random

from model.preprocess import preprocess_image
from model.classifier import predict_image, extract_embedding
from model.search import find_product
from utils.config import DATASET_DIR, STATIC_URL_PREFIX
from utils.dataset import list_images, to_dir_name
from utils.dataset_lookup import lookup_product
from utils.ocr import extract_text
from utils.responses import classification_response

app = FastAPI()

# ============================================================
# STATIC DATASET ACCESS (FOR PRODUCT IMAGES)
# ============================================================
app.mount(
    STATIC_URL_PREFIX,
    StaticFiles(directory=DATASET_DIR),
    name="static"
)

# -------------------------------
# CORS
# -------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------------
# Health
# -------------------------------
@app.get("/")
def root():
    return {"message": "Hybrid Grocery Classifier Running 🚀"}

@app.get("/test")
def test():
    return {"message": "🔥 TEST ENDPOINT WORKING 🔥"}

# ============================================================
# HELPER: GET DATASET IMAGE
# ============================================================
def get_product_image(product: str, category: str):
    category_dir = to_dir_name(category)
    product_dir = to_dir_name(product)

    images = list_images(os.path.join(DATASET_DIR, category_dir, product_dir))
    if not images:
        return None

    return f"{STATIC_URL_PREFIX}/{category_dir}/{product_dir}/{random.choice(images)}"

# ============================================================
# TEXT-ONLY CLASSIFICATION (STABLE)
# ============================================================
@app.post("/classify-text")
async def classify_text(query: str = Form(...)):
    query = query.strip().lower()

    if not query:
        return classification_response(None, None, 0.0, "Text Fallback")

    product, category, confidence = lookup_product(query)

    if product:
        return classification_response(
            product,
            category,
            confidence,
            "Text Dataset Lookup",
            image=get_product_image(product, category),
        )

    return classification_response(query.title(), None, 0.40, "Text Fallback")

# ============================================================
# IMAGE-BASED CLASSIFICATION (DO NOT TOUCH)
# ============================================================
@app.post("/classify")
async def classify(image: UploadFile = File(...)):
    image_bytes = await image.read()
    image_array = preprocess_image(image_bytes)

    # OCR
    try:
        text = extract_text(image_bytes) or ""
        if text.strip():
            product, category, conf = lookup_product(text)
            if product and conf >= 0.85:
                return classification_response(product, category, conf, "OCR + Dataset")
    except Exception:
        pass

    # Image similarity
    try:
        embedding = extract_embedding(image_array)
        prod_img, cat_img, sim_score = find_product(embedding)

        if prod_img and sim_score >= 0.60:
            return classification_response(prod_img, cat_img, sim_score, "Image Similarity Search")
    except Exception:
        pass

    # CNN fallback
    img_category, img_conf = predict_image(image_array)
    if img_conf >= 0.70:
        return classification_response(None, img_category, img_conf, "CNN Category Model")

    return classification_response(None, None, 0.50, "Fallback")
