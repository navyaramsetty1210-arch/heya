# train_ml.py
import json, os
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import joblib

DATA_PATH = "data/intents.json"
OUT_DIR = "models/ml"

os.makedirs(OUT_DIR, exist_ok=True)

# Load JSON
with open(DATA_PATH, "r", encoding="utf-8") as f:
    raw = json.load(f)

# Flatten list of lists into a single list of dicts
data = [item for group in raw for item in group]
df = pd.DataFrame(data)

print("Class counts:\n", df["label"].value_counts())

# Features and labels
X = df["text"].astype(str).values
y = df["label"].astype(str).values

# Safe stratified split (only if all classes have ≥2 samples)
min_counts = df["label"].value_counts().min()
if min_counts < 2:
    print("⚠️ Some classes have <2 samples, skipping stratification.")
    stratify = None
else:
    stratify = y

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=stratify
)

# Build pipeline
pipeline = Pipeline([
    ("tfidf", TfidfVectorizer(
        lowercase=True,
        ngram_range=(1, 2),
        max_features=30000
    )),
    ("clf", LogisticRegression(
        max_iter=1000,
        class_weight="balanced",
        n_jobs=1
    ))
])

# Train and evaluate
pipeline.fit(X_train, y_train)
y_pred = pipeline.predict(X_test)
print("\nClassification Report:\n", classification_report(y_test, y_pred))

# Persist components separately
vec = pipeline.named_steps["tfidf"]
clf = pipeline.named_steps["clf"]
joblib.dump(vec, os.path.join(OUT_DIR, "vectorizer.joblib"))
joblib.dump(clf, os.path.join(OUT_DIR, "classifier.joblib"))
print(f"✅ Saved ML vectorizer + classifier to {OUT_DIR}")
