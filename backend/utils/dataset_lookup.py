from utils.dataset import build_product_map
from utils.keyword_match import match_keyword

PRODUCT_MAP = build_product_map()


def lookup_product(text):
    return match_keyword(text, PRODUCT_MAP, confidence=0.90)
