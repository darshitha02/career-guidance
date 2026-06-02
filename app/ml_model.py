import joblib

model = joblib.load(
    "model/career_model.pkl"
)


def predict_ml_career(skills):

    text = " ".join(skills)

    prediction = model.predict([text])[0]

    probability = max(
        model.predict_proba([text])[0]
    )

    return {
        "career": prediction,
        "confidence": round(probability * 100, 2)
    }