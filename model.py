"""Transfer-learning model: MobileNetV2 base + custom classification head."""
import tensorflow as tf
from tensorflow.keras import layers, models

IMG_SIZE = 224
NUM_CLASSES = 101


def build_model(num_classes: int = NUM_CLASSES,
                img_size: int = IMG_SIZE,
                base_trainable: bool = False):
    """
    Build a MobileNetV2-based classifier.

    Preprocessing and augmentation are baked INTO the model graph, so at
    inference time you can feed raw uint8/float images in [0, 255] directly.

    Returns (model, base_model). Keep a handle on base_model so training can
    unfreeze it for the fine-tuning phase.
    """
    base = tf.keras.applications.MobileNetV2(
        input_shape=(img_size, img_size, 3),
        include_top=False,
        weights="imagenet",
    )
    base.trainable = base_trainable

    inputs = tf.keras.Input(shape=(img_size, img_size, 3))

    # Light augmentation -- only active during training.
    x = layers.RandomFlip("horizontal")(inputs)
    x = layers.RandomRotation(0.10)(x)
    x = layers.RandomZoom(0.10)(x)

    # MobileNetV2 expects inputs scaled to [-1, 1]; do it inside the graph.
    x = tf.keras.applications.mobilenet_v2.preprocess_input(x)

    x = base(x, training=False)
    x = layers.GlobalAveragePooling2D()(x)
    x = layers.Dropout(0.30)(x)
    outputs = layers.Dense(num_classes, activation="softmax")(x)

    model = models.Model(inputs, outputs, name="food_classifier")
    return model, base
