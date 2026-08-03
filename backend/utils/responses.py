"""Shared shape for classification API responses."""

from typing import Optional

UNKNOWN_PRODUCT = "Unknown Product"
UNKNOWN_CATEGORY = "Unknown"


def classification_response(
    product: Optional[str],
    category: Optional[str],
    confidence: float,
    source: str,
    image: Optional[str] = None,
) -> dict:
    return {
        "product": product or UNKNOWN_PRODUCT,
        "category": category or UNKNOWN_CATEGORY,
        "confidence": round(float(confidence), 2),
        "source": source,
        "image": image,
    }
