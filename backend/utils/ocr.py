import pytesseract
import cv2
import numpy as np

def extract_text(image_bytes):
    img_np = np.frombuffer(image_bytes, np.uint8)
    img = cv2.imdecode(img_np, cv2.IMREAD_COLOR)

    if img is None:
        raise ValueError("Image bytes could not be decoded by OpenCV")

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    text = pytesseract.image_to_string(gray)

    return text.lower()
