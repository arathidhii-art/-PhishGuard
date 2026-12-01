"""Train the PhishGuard model.

Usage:
    python train.py                 # trains on a generated demo dataset
    python train.py --data urls.csv # trains on your own CSV with columns: url,label (1=phishing, 0=legit)
"""
import argparse
import csv
import random

import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split

from features import extract_features

LEGIT_DOMAINS = ["google.com", "github.com", "wikipedia.org", "amazon.in", "microsoft.com",
                 "python.org", "stackoverflow.com", "linkedin.com", "tcs.com", "youtube.com",
                 "mongodb.com", "nptel.ac.in", "skillrack.com", "cisco.com", "bbc.com"]
BRANDS = ["paypal", "sbi", "hdfc", "amazon", "google", "microsoft", "netflix", "apple"]
WORDS = ["login", "verify", "update", "secure", "account", "confirm", "signin", "wallet"]
BAD_TLDS = [".tk", ".xyz", ".top", ".ml", ".click", ".work"]


def make_legit():
    d = random.choice(LEGIT_DOMAINS)
    path = random.choice(["", "/", "/about", "/docs/intro", "/search?q=python", "/courses/python-basics"])
    return random.choice(["https://", "https://www."]) + d + path


def make_phish():
    brand, word = random.choice(BRANDS), random.choice(WORDS)
    style = random.randint(0, 3)
    if style == 0:
        return f"http://{brand}-{word}-{random.randint(10, 999)}{random.choice(BAD_TLDS)}/{word}.php?id={random.randint(1000, 99999)}"
    if style == 1:
        return f"http://{random.randint(11, 220)}.{random.randint(1, 250)}.{random.randint(1, 250)}.{random.randint(1, 250)}/{brand}/{word}/index.html"
    if style == 2:
        return f"http://{brand}.{word}.account-check{random.choice(BAD_TLDS)}/{word}?user=me@{brand}.com&token={random.randint(100000, 999999)}"
    return f"https://secure-{brand}.com.{word}-portal{random.choice(BAD_TLDS)}//{word}/confirm"


def build_demo_dataset(n=1500):
    rows = [(make_legit(), 0) for _ in range(n)] + [(make_phish(), 1) for _ in range(n)]
    random.shuffle(rows)
    return rows


def load_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        return [(r["url"], int(r["label"])) for r in csv.DictReader(f)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", help="CSV file with url,label columns")
    args = ap.parse_args()
    random.seed(42)
    rows = load_csv(args.data) if args.data else build_demo_dataset()
    X = [extract_features(u) for u, _ in rows]
    y = [l for _, l in rows]
    X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    model = RandomForestClassifier(n_estimators=150, random_state=42)
    model.fit(X_tr, y_tr)
    print(classification_report(y_te, model.predict(X_te), target_names=["legit", "phishing"]))
    joblib.dump(model, "model.joblib")
    print("Saved model.joblib")


if __name__ == "__main__":
    main()
