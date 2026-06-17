import pandas as pd
import joblib
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report
)
from sklearn.ensemble import RandomForestClassifier

from preprocess import clean_text

# Load dataset
df = pd.read_csv("../dataset/phishing_email.csv")

# Convert labels
df["Label"] = df["Label"].map({
    "Safe": 0,
    "Phishing": 1
})

# Clean emails
df["Cleaned"] = df["EmailText"].apply(clean_text)

# TF-IDF Feature Extraction
vectorizer = TfidfVectorizer(max_features=5000)

X = vectorizer.fit_transform(df["Cleaned"])
y = df["Label"]

# Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Train Model
model = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)

model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)

# Accuracy
accuracy = accuracy_score(y_test, y_pred)

print("=" * 50)
print(f"Model Accuracy: {accuracy * 100:.2f}%")
print("=" * 50)

# Classification Report
report = classification_report(y_test, y_pred)

print("\nClassification Report:\n")
print(report)

# Save Classification Report
with open("../outputs/classification_report.txt", "w") as file:
    file.write(report)

# Confusion Matrix
cm = confusion_matrix(y_test, y_pred)

plt.figure(figsize=(6, 5))

sns.heatmap(
    cm,
    annot=True,
    fmt='d',
    cmap='Blues',
    xticklabels=['Safe', 'Phishing'],
    yticklabels=['Safe', 'Phishing']
)

plt.xlabel("Predicted Label")
plt.ylabel("Actual Label")
plt.title("Phishing Email Detection - Confusion Matrix")

# Save graph
plt.savefig("../outputs/confusion_matrix.png")

plt.show()

# Save Model and Vectorizer
joblib.dump(model, "../models/phishing_model.pkl")
joblib.dump(vectorizer, "../models/vectorizer.pkl")

print("\nModel saved successfully!")
print("Vectorizer saved successfully!")
print("Confusion matrix saved in outputs folder!")
print("Classification report saved in outputs folder!")