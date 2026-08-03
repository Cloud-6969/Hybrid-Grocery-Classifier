import json

from utils.config import TEXT_INDEX_PATH
from utils.keyword_match import match_keyword

with open(TEXT_INDEX_PATH, "r", encoding="utf-8") as f:
    TEXT_INDEX = json.load(f)


def classify_text(text: str):
    return match_keyword(text, TEXT_INDEX, confidence=0.95)
