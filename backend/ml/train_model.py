import pandas as pd
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

# Load dataset
df = pd.read_csv("../datasets/roles_dataset.csv")

# Features and labels
X = df["skills"]
y = df["role"]

# Convert text into vectors
vectorizer = TfidfVectorizer()

X_vectorized = vectorizer.fit_transform(X)

# Train model
model = MultinomialNB()
model.fit(X_vectorized, y)

# Save model
joblib.dump(model, "../models/role_model.pkl")
joblib.dump(vectorizer, "../models/vectorizer.pkl")

print("Model trained successfully!")