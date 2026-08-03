from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

import logging
import os
import random

from PIL import UnidentifiedImageError

from model.preprocess import preprocess_image
from model.classifier import predict_image, extract_embedding
from model.search import find_product
from utils.ocr import extract_text
from utils.dataset_lookup import lookup_product

logger = logging.getLogger(__name__)

app = FastAPI()

# ============================================================
# STATIC DATASET ACCESS (FOR PRODUCT IMAGES)
# ============================================================
DATASET_DIR = "dataset"

if os.path.isdir(DATASET_DIR):
    app.mount(
        "/static",
        StaticFiles(directory=DATASET_DIR),
        name="static"
    )
else:
    logger.warning(
        "Dataset directory %r not found; product images will be unavailable.",
        os.path.abspath(DATASET_DIR),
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
    category_dir = category.replace(" ", "_")
    product_dir = product.replace(" ", "_")

    path = os.path.join(DATASET_DIR, category_dir, product_dir)
    if not os.path.isdir(path):
        return None

    try:
        images = [
            f for f in os.listdir(path)
            if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp"))
        ]
    except OSError:
        logger.exception("Could not list product images in %r", path)
        return None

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

    try:
        product, category, confidence = lookup_product(query)
    except Exception as exc:
        logger.exception("Text dataset lookup failed for query %r", query)
        raise HTTPException(
            status_code=503,
            detail="Product lookup is unavailable.",
        ) from exc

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
    if not image_bytes:
        raise HTTPException(status_code=400, detail="Uploaded image is empty.")

    try:
        image_array = preprocess_image(image_bytes)
    except (UnidentifiedImageError, OSError, ValueError) as exc:
        raise HTTPException(
            status_code=400,
            detail=f"Uploaded file could not be read as an image: {exc}",
        ) from exc

    # OCR: optional enrichment, a failure here must not fail the request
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
    except Exception:
        logger.exception("OCR lookup failed; falling back to image similarity")

    # Image similarity: optional, requires a prebuilt index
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
    except Exception:
        logger.exception("Image similarity search failed; falling back to CNN")

    # CNN fallback: the last resort, so its failure is a real server error
    try:
        img_category, img_conf = predict_image(image_array)
    except Exception as exc:
        logger.exception("CNN classification failed")
        raise HTTPException(
            status_code=503,
            detail="Image classification model is unavailable.",
        ) from exc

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
