import joblib

from preprocess import clean_text

model = joblib.load("../models/phishing_model.pkl")
vectorizer = joblib.load("../models/vectorizer.pkl")

email = input("Enter email content:\n")

cleaned = clean_text(email)

vector = vectorizer.transform([cleaned])

prediction = model.predict(vector)[0]

if prediction == 1:
    print("\n⚠️ Phishing Email")
else:
    print("\n✅ Safe Email")