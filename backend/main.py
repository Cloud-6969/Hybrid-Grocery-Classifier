from fastapi import FastAPI, UploadFile, File, Form, Header, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

import os
import random
import secrets
from pathlib import Path
from typing import Optional

from model.preprocess import preprocess_image
from model.classifier import predict_image, extract_embedding
from model.search import find_product
from utils.ocr import extract_text
from utils.dataset_lookup import lookup_product

# -------------------------------
# Configuration
# -------------------------------
DEBUG = os.getenv("DEBUG", "false").lower() in ("1", "true", "yes")
API_KEY = os.getenv("API_KEY")
ALLOWED_ORIGINS = [
    origin.strip()
    for origin in os.getenv(
        "ALLOWED_ORIGINS", "http://localhost:3000,http://localhost:5173"
    ).split(",")
    if origin.strip()
]
MAX_UPLOAD_BYTES = int(os.getenv("MAX_UPLOAD_BYTES", str(10 * 1024 * 1024)))
MAX_QUERY_LENGTH = int(os.getenv("MAX_QUERY_LENGTH", "200"))
ALLOWED_IMAGE_TYPES = {"image/jpeg", "image/jpg", "image/png", "image/webp"}

app = FastAPI(
    docs_url="/docs" if DEBUG else None,
    redoc_url="/redoc" if DEBUG else None,
    openapi_url="/openapi.json" if DEBUG else None,
)


def require_api_key(x_api_key: Optional[str] = Header(default=None, alias="X-API-Key")):
    """Enforce an API key when API_KEY is configured; a no-op otherwise."""
    if not API_KEY:
        return
    if not x_api_key or not secrets.compare_digest(x_api_key, API_KEY):
        raise HTTPException(status_code=401, detail="Invalid or missing API key")


# ============================================================
# STATIC DATASET ACCESS (FOR PRODUCT IMAGES)
# ============================================================
DATASET_DIR = Path(os.getenv("DATASET_DIR", "dataset")).resolve()

if DATASET_DIR.is_dir():
    app.mount(
        "/static",
        StaticFiles(directory=str(DATASET_DIR)),
        name="static"
    )

# -------------------------------
# CORS
# -------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type", "X-API-Key"],
)

# -------------------------------
# Health
# -------------------------------
@app.get("/")
def root():
    return {"message": "Hybrid Grocery Classifier Running 🚀"}


if DEBUG:
    @app.get("/test")
    def test():
        return {"message": "🔥 TEST ENDPOINT WORKING 🔥"}

# ============================================================
# HELPER: GET DATASET IMAGE
# ============================================================
def get_product_image(product: str, category: str):
    category_dir = category.replace(" ", "_")
    product_dir = product.replace(" ", "_")

    path = (DATASET_DIR / category_dir / product_dir).resolve()

    # Reject anything that escapes the dataset directory
    if not path.is_relative_to(DATASET_DIR) or not path.is_dir():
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
@app.post("/classify-text", dependencies=[Depends(require_api_key)])
async def classify_text(query: str = Form(..., max_length=MAX_QUERY_LENGTH)):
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
@app.post("/classify", dependencies=[Depends(require_api_key)])
async def classify(image: UploadFile = File(...)):
    if image.content_type not in ALLOWED_IMAGE_TYPES:
        raise HTTPException(
            status_code=415,
            detail=f"Unsupported image type: {image.content_type}",
        )

    image_bytes = await image.read(MAX_UPLOAD_BYTES + 1)
    if len(image_bytes) > MAX_UPLOAD_BYTES:
        raise HTTPException(
            status_code=413,
            detail=f"Image exceeds the {MAX_UPLOAD_BYTES} byte limit",
        )
    if not image_bytes:
        raise HTTPException(status_code=400, detail="Empty image upload")

    try:
        image_array = preprocess_image(image_bytes)
    except Exception:
        raise HTTPException(status_code=400, detail="Uploaded file is not a valid image")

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
    except Exception:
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
    except Exception:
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
