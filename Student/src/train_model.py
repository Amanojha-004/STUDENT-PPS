# train_model.py
# This file trains the machine learning model

import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

from utils import load_data, split_features_target

# ===== STEP 1: LOAD DATA =====
data = load_data("../data/student_data.csv")

# ===== STEP 2: SPLIT FEATURES =====
X, y = split_features_target(data)

# ===== STEP 3: TRAIN TEST SPLIT =====
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ===== STEP 4: TRAIN MODEL =====
model = RandomForestClassifier()
model.fit(X_train, y_train)

# ===== STEP 5: TEST MODEL =====
y_pred = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_pred))

# ===== STEP 6: SAVE MODEL =====
pickle.dump(model, open("../models/student_model.pkl", "wb"))

print("Model saved successfully!")