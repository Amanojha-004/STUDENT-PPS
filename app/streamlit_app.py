import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from src.predict import predict_student
from src.evaluate import detect_weakness, get_study_advice
from src.config import DATA_PATH

# ---------------- LOGIN SYSTEM ----------------
# def login():

#     st.title("🔐 Student Login")

#     username = st.text_input("Username")
#     password = st.text_input("Password", type="password")

#     if st.button("Login"):

#         if username == "admin" and password == "1234":
#             st.session_state["logged_in"] = True
#         else:
#             st.error("Invalid credentials")


# if "logged_in" not in st.session_state:
#     st.session_state["logged_in"] = False

# if not st.session_state["logged_in"]:
#     login()
#     st.stop()
# ---------------------- PAGE CONFIG ----------------------
st.set_page_config(page_title=" Student System", layout="wide")

st.title("🎓 AI Student Performance System")


# ---------------------- SIDEBAR ----------------------
# st.sidebar.header("📌 Navigation")
section = st.sidebar.radio("", ["Dashboard", "Prediction", "Insights"])


# ====================== DASHBOARD ======================
if section == "Dashboard":

    st.header("📊 Student Data Dashboard")

    df = pd.read_csv(DATA_PATH)

    if st.checkbox("Show Raw Data"):
        st.dataframe(df)

    col1, col2 = st.columns(2)

    # Score Distribution
    with col1:
        st.subheader("Score Distribution")
        fig, ax = plt.subplots()
        ax.hist(df["final_score"], bins=10)
        st.pyplot(fig)

    # Study vs Score
    with col2:
        st.subheader("Hours Studied vs Score")
        fig2, ax2 = plt.subplots()
        ax2.scatter(df["hours_studied"], df["final_score"])
        st.pyplot(fig2)


# ====================== PREDICTION ======================
elif section == "Prediction":

    st.header("📥 Enter Student Details")

    hours = st.slider("Hours Studied", 0, 10)
    attendance = st.slider("Attendance (%)", 0, 100)
    parent_edu = st.selectbox("Parent Education Level", [0, 1, 2])
    prev_score = st.slider("Previous Score", 0, 100)

    if st.button("🚀 Predict Performance"):

        data = [hours, attendance, parent_edu, prev_score]
        result = predict_student(data)

        st.subheader("📊 Prediction Result")

        st.success(f"Predicted Final Score: {result:.2f}")

        # Performance Category
        if result < 50:
            st.error("⚠️ At Risk")
        elif result < 75:
            st.warning("🙂 Average")
        else:
            st.success("🎉 Excellent")

        # ---------------- Weakness Detection ----------------
        st.subheader("⚠️ Weakness Detection")

        weaknesses = detect_weakness(hours, attendance, prev_score)

        if weaknesses:
            for w in weaknesses:
                st.write(f"- {w}")
        else:
            st.success("No major weaknesses 🎉")

        # ---------------- Study Advice ----------------
        st.subheader("📚 Study Recommendation")

        advice = get_study_advice(result)
        st.write(advice)


# ====================== INSIGHTS ======================
elif section == "Insights":

    st.header("🧠 Model Insights")

    st.write("""
    This model has learned that:

    - 📌 Study hours strongly impact performance  
    - 📌 Previous scores indicate consistency  
    - 📌 Attendance affects discipline  
    """)

    st.info("💡 Tip: Focus on consistency rather than last-minute study.")