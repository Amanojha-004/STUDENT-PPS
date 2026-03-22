import joblib
import numpy as np
import os

from .config import MODEL_PATH
from .train_model import train_and_save


def load_model():

    if not os.path.exists(MODEL_PATH):
        print("Model not found → training...")
        train_and_save()

    return joblib.load(MODEL_PATH)


model = load_model()


def predict_student(data):
    data = np.array(data).reshape(1, -1)
    return model.predict(data)[0]