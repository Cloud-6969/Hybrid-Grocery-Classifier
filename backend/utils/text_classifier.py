import json
import os

TEXT_INDEX_PATH = os.path.join("utils", "text_index.json")

_TEXT_INDEX = None


def _load_text_index():
    global _TEXT_INDEX

    if _TEXT_INDEX is None:
        try:
            with open(TEXT_INDEX_PATH, "r", encoding="utf-8") as f:
                _TEXT_INDEX = json.load(f)
        except FileNotFoundError as exc:
            raise RuntimeError(
                f"Text index {os.path.abspath(TEXT_INDEX_PATH)!r} not found. "
                "Build it with `python -m utils.build_text_index`."
            ) from exc
        except json.JSONDecodeError as exc:
            raise RuntimeError(
                f"Text index {os.path.abspath(TEXT_INDEX_PATH)!r} is not valid JSON; rebuild it."
            ) from exc

    return _TEXT_INDEX


def classify_text(text: str):
    text = text.lower().strip()

    for product, category in _load_text_index().items():
        if product in text:
            return product.title(), category, 0.95

    return None, None, None
