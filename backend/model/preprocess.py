from PIL import Image
import numpy as np
import io
from tensorflow.keras.applications.efficientnet import preprocess_input

from utils.config import IMAGE_SIZE

def preprocess_image(image_bytes: bytes) -> np.ndarray:
    image = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    image = image.resize(IMAGE_SIZE)

    image_array = np.array(image).astype("float32")
    image_array = np.expand_dims(image_array, axis=0)

    # EfficientNet-specific normalization
    image_array = preprocess_input(image_array)

    return image_array
