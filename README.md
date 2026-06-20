# 🍽️ Food Calorie Estimator

A food image classification system that identifies a dish from a photo and
estimates its calories, served through an interactive web UI.

- **Model:** transfer learning with a **MobileNetV2** CNN base + a custom head
- **Dataset:** [Food-101](https://www.tensorflow.org/datasets/catalog/food101) (101 classes, 101k images)
- **Calories:** per-serving lookup table for all 101 dishes
- **UI:** Streamlit app with image upload, top-k predictions, and confidence

---

## Project structure

```
food-calorie-estimator/
├── app.py                      # Streamlit UI (entry point)
├── model.py                    # MobileNetV2 transfer-learning model
├── train.py                    # Train on Food-101 (2-phase transfer learning)
├── predict.py                  # Inference with your trained model
├── predict_pretrained.py       # Optional pretrained backend (instant demo)
├── calorie_data.py             # Calorie lookup for all 101 classes
├── requirements.txt            # Core dependencies
└── requirements-pretrained.txt # Optional extras for the quick demo
```

---

## Setup

```bash
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Option A — Quick demo (no training, runs in minutes)

Uses a pretrained Food-101 model so you can see the UI immediately.

```bash
pip install -r requirements-pretrained.txt
streamlit run app.py
```

In the sidebar, pick **"Quick demo (pretrained)"**, then upload a food photo.

## Option B — Train your own CNN (the real project)

```bash
python train.py
```

This downloads Food-101 (~5 GB) directly from the official ETH Zurich source on
first run (no `tensorflow_datasets`), uses the dataset's official train/test
split, and trains in two phases:
1. Freeze the MobileNetV2 base, train only the new head.
2. Unfreeze the top layers and fine-tune at a low learning rate.

Training is **much** faster on a GPU. When it finishes you'll have
`food_model.keras` and `class_names.json`. Then launch the UI:

```bash
streamlit run app.py
```

The sidebar will now offer **"Trained CNN (your model)"**.

---

## How it works

1. **Classification** — the image is resized to 224×224 and passed through the
   CNN, which outputs a probability over 101 food classes. Preprocessing and
   light augmentation are baked into the model graph.
2. **Calorie estimation** — the predicted label is looked up in
   `calorie_data.py` to return an approximate calorie value and serving size.
3. **UI** — Streamlit displays the top prediction, calories, confidence, and
   the next most likely dishes.

## Notes & limitations

- Calorie values are **rough per-serving estimates**; real values depend on
  portion size, recipe, and preparation.
- The model only recognizes the 101 Food-101 categories.
- Accuracy improves with more fine-tuning epochs and a GPU.

## Ideas to extend

- Swap MobileNetV2 for EfficientNetB0/B3 for higher accuracy.
- Add portion-size estimation (e.g., a reference object or depth) for better
  calorie accuracy.
- Add Grad-CAM heatmaps to show which regions drove the prediction.
- Log predictions to build a personal food diary.
