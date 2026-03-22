import streamlit as st
import pandas as pd
import pickle
import os

from src.train_model import train_model

st.set_page_config(page_title="Student Predictor", layout="centered")

st.title("🎓 Student Performance Predictor")

# =========================
# FILE UPLOAD
# =========================
st.header("📂 Upload CSV Dataset")

uploaded_file = st.file_uploader("Upload student_data.csv", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.write("Preview Data:", df.head())

    # Save temporarily
    path = "data/temp.csv"
    os.makedirs("data", exist_ok=True)
    df.to_csv(path, index=False)

    if st.button("🚀 Train Model"):
        acc = train_model(path)
        st.success(f"Model Trained! Accuracy: {acc:.2f}")

# PREDICTION SECTION

st.header("🔮 Predict Student Result")

# Input fields
study_hours = st.slider("Study Hours", 0, 12, 5)
attendance = st.slider("Attendance (%)", 0, 100, 70)
assignments = st.slider("Assignments Completed", 0, 10, 5)
previous_score = st.slider("Previous Score", 0, 100, 60)
extracurricular = st.selectbox("Extracurricular", [0, 1])

# Load model if exists
if os.path.exists("models/student_model.pkl"):
    model = pickle.load(open("models/student_model.pkl", "rb"))

    if st.button("Predict"):
        features = [[
            study_hours,
            attendance,
            assignments,
            previous_score,
            extracurricular
        ]]

        result = model.predict(features)[0]

        if result == "pass":
            st.success("Student will PASS")
        else:
            st.error(" Student will FAIL")

else:
    st.warning(" Train the model first!")