# intent_ml.py
import joblib, os, numpy as np

MODEL_DIR = "models/ml"
VEC_PATH = os.path.join(MODEL_DIR, "vectorizer.joblib")
CLF_PATH = os.path.join(MODEL_DIR, "classifier.joblib")

_vectorizer = joblib.load(VEC_PATH)
_classifier = joblib.load(CLF_PATH)

def get_intent_ml(text: str):
    X = _vectorizer.transform([text])
    probs = _classifier.predict_proba(X)[0]
    classes = _classifier.classes_
    idx = int(np.argmax(probs))
    return classes[idx], float(probs[idx])
