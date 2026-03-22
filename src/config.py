import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_PATH = os.path.join(BASE_DIR, "data", "student_dummy.csv")
MODEL_PATH = os.path.join(BASE_DIR, "models", "model.pkl")