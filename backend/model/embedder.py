import tensorflow as tf
import numpy as np

model = tf.keras.applications.MobileNetV2(
    weights="imagenet",
    include_top=False,
    pooling="avg",
    input_shape=(224, 224, 3)
)

def embed(image_array: np.ndarray) -> np.ndarray:
    return model.predict(image_array, verbose=0)[0]
