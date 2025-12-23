from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

import os
import random

from model.preprocess import preprocess_image
from model.classifier import predict_image, extract_embedding
from model.search import find_product
from utils.ocr import extract_text
from utils.dataset_lookup import lookup_product

app = FastAPI()

# ============================================================
# STATIC DATASET ACCESS (FOR PRODUCT IMAGES)
# ============================================================
app.mount(
    "/static",
    StaticFiles(directory="dataset"),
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
DATASET_DIR = "dataset"

def get_product_image(product: str, category: str):
    category_dir = category.replace(" ", "_")
    product_dir = product.replace(" ", "_")

    path = os.path.join(DATASET_DIR, category_dir, product_dir)
    if not os.path.exists(path):
        return None

    images = [
        f for f in os.listdir(path)
        if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp"))
    ]

    if not images:
        return None

    return f"/static/{category_dir}/{product_dir}/{random.choice(images)}"

# ============================================================
# TEXT-ONLY CLASSIFICATION (STABLE)
# ============================================================
@app.post("/classify-text")
async def classify_text(query: str = Form(...)):
    query = query.strip().lower()

    if not query:
        return {
            "product": "Unknown Product",
            "category": "Unknown",
            "confidence": 0.0,
            "source": "Text Fallback",
            "image": None
        }

    product, category, confidence = lookup_product(query)

    if product:
        image_url = get_product_image(product, category)

        return {
            "product": product,
            "category": category,
            "confidence": round(confidence, 2),
            "source": "Text Dataset Lookup",
            "image": image_url
        }

    return {
        "product": query.title(),
        "category": "Unknown",
        "confidence": 0.40,
        "source": "Text Fallback",
        "image": None
    }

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
                return {
                    "product": product,
                    "category": category,
                    "confidence": round(conf, 2),
                    "source": "OCR + Dataset"
                }
    except:
        pass

    # Image similarity
    try:
        embedding = extract_embedding(image_array)
        prod_img, cat_img, sim_score = find_product(embedding)

        if prod_img and sim_score >= 0.60:
            return {
                "product": prod_img,
                "category": cat_img,
                "confidence": round(sim_score, 2),
                "source": "Image Similarity Search"
            }
    except:
        pass

    # CNN fallback
    img_category, img_conf = predict_image(image_array)
    if img_conf >= 0.70:
        return {
            "product": "Unknown Product",
            "category": img_category,
            "confidence": round(img_conf, 2),
            "source": "CNN Category Model"
        }

    return {
        "product": "Unknown Product",
        "category": "Unknown",
        "confidence": 0.50,
        "source": "Fallback"
    }
