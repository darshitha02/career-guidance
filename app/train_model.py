import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.ensemble import RandomForestClassifier
import joblib
import os

os.makedirs("model", exist_ok=True)

data = {
    "skills": [
        "python pandas machine learning",
        "javascript react html css",
        "linux networking cybersecurity",
        "aws docker kubernetes",
        "tensorflow deep learning python"
    ],

    "career": [
        "Data Scientist",
        "Web Developer",
        "Cybersecurity Engineer",
        "Cloud Engineer",
        "AI/ML Engineer"
    ]
}

df = pd.DataFrame(data)

model = Pipeline([
    ("vectorizer", CountVectorizer()),
    ("classifier", RandomForestClassifier())
])

model.fit(df["skills"], df["career"])

joblib.dump(
    model,
    "model/career_model.pkl"
)

print("ML Model trained successfully")