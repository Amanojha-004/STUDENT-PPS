# predict.py
# This file tests the trained model

import pickle
import numpy as np

# ===== LOAD MODEL =====
model = pickle.load(open("../models/student_model.pkl", "rb"))

def predict_student(data):
    """
    Predict student result
    data = [study_hours, attendance, assignments, previous_score, extracurricular]
    """
    arr = np.array([data])
    return model.predict(arr)[0]


# ===== TEST =====
if __name__ == "__main__":
    sample = [6, 80, 7, 70, 1]
    result = predict_student(sample)
    print("Prediction:", result)