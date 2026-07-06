import joblib
import pandas as pd
from preprocess import extract_features, FEATURE_NAMES
from typosquat import check_typosquatting

_model = None

def load_model():
    global _model
    if _model is None:
        _model = joblib.load("models/phishing_model.pkl")
    return _model

def predict_url(url: str) -> dict:
    model = load_model()
    features = pd.DataFrame([extract_features(url)], columns=FEATURE_NAMES)
    pred = model.predict(features)[0]
    proba = model.predict_proba(features)[0]

    label = "Phishing" if pred == 1 else "Legitimate"
    confidence = round(max(proba) * 100, 2)

    typosquat = check_typosquatting(url)

    return {
        "url": url,
        "label": label,
        "is_phishing": bool(pred == 1),
        "confidence": confidence,
        "typosquat": typosquat
    }
