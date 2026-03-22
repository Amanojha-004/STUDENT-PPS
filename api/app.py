# app.py
# Flask API to serve predictions

from flask import Flask, request, jsonify
import pickle
import numpy as np

app = Flask(__name__)

# ===== LOAD MODEL =====
model = pickle.load(open("../models/student_model.pkl", "rb"))

@app.route("/")
def home():
    return "Student Prediction API Running 🚀"


@app.route("/predict", methods=["POST"])
def predict():
    """
    Expected JSON:
    {
      "study_hours": 6,
      "attendance": 80,
      "assignments": 7,
      "previous_score": 70,
      "extracurricular": 1
    }
    """
    data = request.json

    # Convert input into array
    features = np.array([[
        data["study_hours"],
        data["attendance"],
        data["assignments"],
        data["previous_score"],
        data["extracurricular"]
    ]])

    # Prediction
    result = model.predict(features)[0]

    return jsonify({
        "prediction": result
    })


if __name__ == "__main__":
    app.run(debug=True)