# intent_dl.py
import torch
from transformers import DistilBertTokenizerFast, DistilBertForSequenceClassification

MODEL_DIR = "models/dl"
_tokenizer = DistilBertTokenizerFast.from_pretrained(MODEL_DIR)
_model = DistilBertForSequenceClassification.from_pretrained(MODEL_DIR)
_model.eval()

def get_intent_dl(text: str):
    inputs = _tokenizer(text, return_tensors="pt", truncation=True, padding=True, max_length=64)
    with torch.no_grad():
        outputs = _model(**inputs)
        logits = outputs.logits
    probs = torch.nn.functional.softmax(logits, dim=-1)[0]
    conf, idx = torch.max(probs, dim=0)
    intent = _model.config.id2label[idx.item()]
    return intent, conf.item()
