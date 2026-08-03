from tensorflow import keras
from tensorflow.keras import layers

from utils.config import DATASET_DIR, IMAGE_SIZE, MODEL_PATH

BATCH_SIZE = 32
VALIDATION_SPLIT = 0.2
SEED = 42


def load_split(subset: str):
    return keras.utils.image_dataset_from_directory(
        DATASET_DIR,
        validation_split=VALIDATION_SPLIT,
        subset=subset,
        seed=SEED,
        image_size=IMAGE_SIZE,
        batch_size=BATCH_SIZE
    )


train_ds = load_split("training")
val_ds = load_split("validation")

class_names = train_ds.class_names
print("Classes:", class_names)

# Data Augmentation
data_augmentation = keras.Sequential([
    layers.RandomFlip("horizontal"),
    layers.RandomRotation(0.1),
    layers.RandomZoom(0.1),
    layers.RandomContrast(0.1),
])

# Base model (pretrained)
base_model = keras.applications.MobileNetV2(
    input_shape=IMAGE_SIZE + (3,),
    include_top=False,
    weights="imagenet"
)

base_model.trainable = False

# Full model
model = keras.Sequential([
    data_augmentation,
    layers.Rescaling(1./255),
    base_model,
    layers.GlobalAveragePooling2D(),
    layers.Dense(128, activation="relu"),
    layers.Dropout(0.3),
    layers.Dense(len(class_names), activation="softmax")
])

model.compile(
    optimizer="adam",
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"]
)

model.summary()

# Train
model.fit(
    train_ds,
    validation_data=val_ds,
    epochs=10
)

# Save model
model.save(MODEL_PATH)
print("✅ Model saved!")
