# Student Performance Prediction 🚀

## 📌 Overview
This project predicts whether a student will PASS or FAIL based on:
- Study hours
- Attendance
- Assignments
- Previous score
- Extracurricular activity

## ⚙️ Setup

### 1. Install dependencies
pip install -r requirements.txt

### 2. Train model
cd src
python train_model.py

### 3. Run API
cd ../api
python app.py

## 🔗 API Endpoint

POST /predict

Example JSON:
{
  "study_hours": 6,
  "attendance": 80,
  "assignments": 7,
  "previous_score": 70,
  "extracurricular": 1
}