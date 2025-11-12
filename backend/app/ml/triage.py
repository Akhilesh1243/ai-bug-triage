# backend/app/ml/triage.py
import joblib
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# -----------------------------
# 1️⃣ Training sample data (tiny simulation)
# -----------------------------
training_data = [
    ("UI button not working", "low", "frontend"),
    ("Server crash when uploading files", "high", "backend"),
    ("Database connection timeout", "high", "database"),
    ("Add search bar to homepage", "medium", "feature"),
    ("Fix typo in documentation", "low", "documentation"),
    ("API returns 500 error", "high", "backend"),
]

texts = [t[0] for t in training_data]
priorities = [t[1] for t in training_data]
categories = [t[2] for t in training_data]

# -----------------------------
# 2️⃣ Vectorizer + Models
# -----------------------------
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(texts)

priority_model = LogisticRegression()
priority_model.fit(X, priorities)

category_model = LogisticRegression()
category_model.fit(X, categories)

# -----------------------------
# 3️⃣ Save models (optional)
# -----------------------------
os.makedirs("backend/app/ml/models", exist_ok=True)
joblib.dump(vectorizer, "backend/app/ml/models/vectorizer.pkl")
joblib.dump(priority_model, "backend/app/ml/models/priority.pkl")
joblib.dump(category_model, "backend/app/ml/models/category.pkl")

# -----------------------------
# 4️⃣ Prediction Functions
# -----------------------------
def auto_triage(description: str):
    """Predicts issue priority and category using ML."""
    vectorizer = joblib.load("backend/app/ml/models/vectorizer.pkl")
    priority_model = joblib.load("backend/app/ml/models/priority.pkl")
    category_model = joblib.load("backend/app/ml/models/category.pkl")

    X = vectorizer.transform([description])
    predicted_priority = priority_model.predict(X)[0]
    predicted_category = category_model.predict(X)[0]
    return predicted_priority, predicted_category

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def is_duplicate(new_text, existing_issues, threshold=0.8):
    """
    Check if the new issue text is a duplicate of any existing issue.
    Uses TF-IDF + cosine similarity on issue titles and descriptions.
    """
    if not existing_issues:
        return None

    # Extract only text fields (title + description)
    all_texts = []
    for issue in existing_issues:
        combined_text = f"{issue.title or ''} {issue.description or ''}".strip()
        all_texts.append(combined_text)

    # Add the new issue's text at the end
    corpus = all_texts + [new_text]

    # Vectorize all texts
    vectorizer = TfidfVectorizer(stop_words='english')
    vectors = vectorizer.fit_transform(corpus)

    # Compute cosine similarity between new issue and existing ones
    similarities = cosine_similarity(vectors[-1], vectors[:-1])[0]

    # Find the most similar existing issue
    max_sim = max(similarities)
    if max_sim >= threshold:
        duplicate_index = similarities.argmax()
        return existing_issues[duplicate_index].id  # Return the ID of the duplicate issue

    return None

