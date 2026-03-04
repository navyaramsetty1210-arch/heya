# train_dl.py


import json, os
from datasets import Dataset
from transformers import (
    DistilBertTokenizerFast,
    DistilBertForSequenceClassification,
    Trainer, TrainingArguments
)
from transformers.training_args import TrainingArguments

import transformers
print("Transformers version in use:", transformers.__version__)
from transformers import TrainingArguments
print("TrainingArguments module path:", TrainingArguments.__module__)
print("TrainingArguments class file:", TrainingArguments.__module__, TrainingArguments.__doc__[:200])

DATA_PATH = "data/intents.json"
OUT_DIR = "models/dl"

os.makedirs(OUT_DIR, exist_ok=True)

with open(DATA_PATH, "r", encoding="utf-8") as f:
    raw = json.load(f)

# Flatten list of lists into a single list of dicts
data = [item for group in raw for item in group]

texts = [d["text"] for d in data]
labels = [d["label"] for d in data]

unique_labels = sorted(set(labels))
label2id = {l: i for i, l in enumerate(unique_labels)}
id2label = {i: l for l, i in label2id.items()}

dataset = Dataset.from_dict({"text": texts, "label": [label2id[l] for l in labels]})

tokenizer = DistilBertTokenizerFast.from_pretrained("distilbert-base-uncased")

def tokenize(batch):
    return tokenizer(batch["text"], padding="max_length", truncation=True, max_length=64)

dataset = dataset.map(tokenize, batched=True)
dataset = dataset.train_test_split(test_size=0.2, seed=42)
train_ds = dataset["train"]
eval_ds = dataset["test"]
train_ds.set_format(type="torch", columns=["input_ids", "attention_mask", "label"])
eval_ds.set_format(type="torch", columns=["input_ids", "attention_mask", "label"])

model = DistilBertForSequenceClassification.from_pretrained(
    "distilbert-base-uncased",
    num_labels=len(unique_labels),
    id2label=id2label,
    label2id=label2id
)

args = TrainingArguments(
    output_dir=OUT_DIR,
    eval_strategy="epoch",         # ✅ correct in your build
    save_strategy="epoch",
    num_train_epochs=5,
    per_device_train_batch_size=16,
    per_device_eval_batch_size=16,
    learning_rate=5e-5,
    logging_dir=os.path.join(OUT_DIR, "logs"),
    logging_steps=20
)


trainer = Trainer(
    model=model,
    args=args,
    train_dataset=train_ds,
    eval_dataset=eval_ds
)

trainer.train()
model.save_pretrained(OUT_DIR)
tokenizer.save_pretrained(OUT_DIR)
print(f"Saved DL model + tokenizer to {OUT_DIR}")
