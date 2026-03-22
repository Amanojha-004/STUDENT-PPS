import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import pickle

# LOAD DATA
data = pd.read_csv("student_data.csv")

# INPUT & OUTPUT
X = data.drop("result", axis=1)
y = data["result"]

# SPLIT
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# MODEL
model = RandomForestClassifier()
model.fit(X_train, y_train)

# TEST
y_pred = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_pred))

# SAVE MODEL
pickle.dump(model, open("student_model.pkl", "wb"))