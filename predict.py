"""Inference for the trained Keras food classifier."""
import json
import numpy as np
import tensorflow as tf
from PIL import Image

from calorie_data import get_calories

IMG_SIZE = 224


class FoodPredictor:
    """Loads the trained Keras model and predicts food class + calories."""

    backend_name = "Trained CNN (MobileNetV2)"

    def __init__(self,
                 model_path: str = "food_model.keras",
                 class_names_path: str = "class_names.json"):
        self.model = tf.keras.models.load_model(model_path)
        with open(class_names_path) as f:
            self.class_names = json.load(f)

    def predict(self, image: Image.Image, top_k: int = 3) -> list[dict]:
        img = image.convert("RGB").resize((IMG_SIZE, IMG_SIZE))
        arr = np.expand_dims(np.array(img, dtype=np.float32), axis=0)
        preds = self.model.predict(arr, verbose=0)[0]

        top_idx = preds.argsort()[-top_k:][::-1]
        results = []
        for i in top_idx:
            label = self.class_names[i]
            cal = get_calories(label)
            results.append({
                "label": label,
                "confidence": float(preds[i]),
                "calories": cal["calories"],
                "serving": cal["serving"],
            })
        return results
