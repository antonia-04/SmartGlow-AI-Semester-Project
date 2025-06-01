from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import JSONResponse
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import numpy as np
import io
from PIL import Image
from fastapi.staticfiles import StaticFiles


app = FastAPI()

from fastapi.middleware.cors import CORSMiddleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.mount("/", StaticFiles(directory="static", html=True), name="static")

# load once at startup
acne_model = load_model("acne_model.h5")

# class names for acne model
ACNE_CLASS_NAMES = ['acne_level1', 'acne_level2', 'acne_level3', 'clear_skin']

# wrinkles_model = load_model("wrinkles_model.h5")
# blackheads_model = load_model("blackheads_model.h5")
# darkspots_model = load_model("darkspots_model.h5")

def preprocess_image(image_bytes) -> np.ndarray:
    img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    img = img.resize((224, 224))
    img_array = image.img_to_array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)  # batch dimension
    return img_array

def predict_acne(img_array: np.ndarray):
    preds = acne_model.predict(img_array)
    class_idx = np.argmax(preds)
    confidence = preds[0][class_idx]
    label = ACNE_CLASS_NAMES[class_idx]
    return label, float(confidence)

# TODO:implement the other prediction functions when models are ready
# def predict_wrinkles(img_array: np.ndarray):
#     preds = wrinkles_model.predict(img_array)
#     ...
#     return label, confidence

# def predict_blackheads(img_array: np.ndarray):
#     ...

# def predict_darkspots(img_array: np.ndarray):
#     ...

@app.post("/analyze-skin")
async def analyze_skin(image: UploadFile = File(...)):
    if not image.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="File is not an image.")
    image_bytes = await image.read()
    img_array = preprocess_image(image_bytes)

    # acne prediction
    acne_label, acne_confidence = predict_acne(img_array)

    # AICI NU STIU CUM SA SCRIU, VEDEM CAND FACEM MODELELE PENTRU WRINKLES, BLACKHEADS SI DARK SPOTS
    recommendations = []
    if acne_label != "clear_skin":
        recommendations.append("Produs pentru tratarea acneei")
    else:
        recommendations.append("Produs pentru menținerea pielii curate")

    return JSONResponse({
        "acne": {
            "label": acne_label,
            "confidence": acne_confidence
        },
        # "wrinkles": {"label": wrinkles_label, "confidence": wrinkles_confidence},
        # "blackheads": {"label": blackheads_label, "confidence": blackheads_confidence},
        # "dark_spots": {"label": darkspots_label, "confidence": darkspots_confidence},
        # "recommendations": recommendations
    })
