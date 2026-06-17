import joblib

# Load saved files
model = joblib.load("../models/role_model.pkl")
vectorizer = joblib.load("../models/vectorizer.pkl")


def predict_role(skills):

    skills_vector = vectorizer.transform([skills])

    prediction = model.predict(skills_vector)

    return prediction[0]