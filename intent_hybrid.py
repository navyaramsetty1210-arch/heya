# intent_hybrid.py
from intent_dl import get_intent_dl
from intent_ml import get_intent_ml

DEFAULT_THRESHOLD = 0.60

def get_intent(text: str, threshold: float = DEFAULT_THRESHOLD):
    """
    Hybrid intent: use DL first; if low confidence, fallback to ML.
    Returns (intent, confidence).
    """
    intent_dl, conf_dl = get_intent_dl(text)
    if conf_dl >= threshold:
        return intent_dl, conf_dl
    intent_ml, conf_ml = get_intent_ml(text)
    return intent_ml, conf_ml
