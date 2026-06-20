"""
Optional: instant-demo backend using a pretrained Food-101 model from
Hugging Face (nateraw/food). Lets you try the UI before training your own CNN.

Requires the optional extras:  pip install -r requirements-pretrained.txt
"""
from PIL import Image
from calorie_data import get_calories


class PretrainedPredictor:
    """Same .predict() interface as FoodPredictor, backed by a pretrained model."""

    backend_name = "Pretrained model (nateraw/food)"

    def __init__(self, model_name: str = "nateraw/food"):
        from transformers import pipeline  # imported lazily
        self.pipe = pipeline("image-classification", model=model_name)

    def predict(self, image: Image.Image, top_k: int = 3) -> list[dict]:
        preds = self.pipe(image.convert("RGB"), top_k=top_k)
        results = []
        for p in preds:
            label = p["label"]
            cal = get_calories(label)
            results.append({
                "label": label,
                "confidence": float(p["score"]),
                "calories": cal["calories"],
                "serving": cal["serving"],
            })
        return results
