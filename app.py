"""
Interactive Streamlit UI for the Food Calorie Estimator.

Run with:
    streamlit run app.py
"""
import os
import streamlit as st
from PIL import Image

st.set_page_config(page_title="Food Calorie Estimator", page_icon="🍽️", layout="centered")

MODEL_PATH = "food_model.keras"


@st.cache_resource(show_spinner=False)
def load_trained():
    from predict import FoodPredictor
    return FoodPredictor(model_path=MODEL_PATH)


@st.cache_resource(show_spinner=False)
def load_pretrained():
    from predict_pretrained import PretrainedPredictor
    return PretrainedPredictor()


def pretty(label: str) -> str:
    return label.replace("_", " ").title()


st.title("🍽️ Food Calorie Estimator")
st.caption("Upload a food photo to identify the dish and estimate its calories.")

# ---- Backend selection ----
trained_available = os.path.exists(MODEL_PATH)
options = []
if trained_available:
    options.append("Trained CNN (your model)")
options.append("Quick demo (pretrained)")

with st.sidebar:
    st.header("Settings")
    backend = st.radio("Model backend", options, index=0)
    top_k = st.slider("Predictions to show", 1, 5, 3)
    if not trained_available:
        st.info("No trained model found (`food_model.keras`). "
                "Run `python train.py` to train your own, or use the "
                "pretrained quick demo for now.")

# ---- Load chosen predictor ----
try:
    if backend.startswith("Trained"):
        predictor = load_trained()
    else:
        predictor = load_pretrained()
except Exception as e:  # noqa: BLE001
    st.error(f"Could not load the model backend: {e}")
    st.stop()

st.caption(f"Active backend: **{predictor.backend_name}**")

# ---- Image input & prediction ----
uploaded = st.file_uploader("Choose a food image", type=["jpg", "jpeg", "png"])

if uploaded is not None:
    image = Image.open(uploaded)
    st.image(image, caption="Uploaded image", use_container_width=True)

    with st.spinner("Analyzing..."):
        results = predictor.predict(image, top_k=top_k)

    top = results[0]
    st.subheader(pretty(top["label"]))

    cal_text = f"{top['calories']} kcal" if top["calories"] is not None else "n/a"
    st.metric("Estimated calories", cal_text,
              help=f"per {top['serving']}" if top["calories"] else None)
    st.progress(min(top["confidence"], 1.0),
                text=f"Confidence: {top['confidence'] * 100:.1f}%")

    if len(results) > 1:
        st.markdown("**Other possibilities**")
        for r in results[1:]:
            cal = f"{r['calories']} kcal" if r["calories"] is not None else "n/a"
            st.write(f"- {pretty(r['label'])} — {cal} "
                     f"({r['confidence'] * 100:.1f}%)")

    st.caption("⚠️ Calorie values are rough per-serving estimates and vary with "
               "portion size and preparation.")
else:
    st.info("Upload a JPG or PNG to get started.")
