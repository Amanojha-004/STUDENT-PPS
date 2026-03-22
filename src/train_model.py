from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_absolute_error
import joblib
import os

from .data_loader import load_data
from .config import MODEL_PATH


def train_and_save():

    X, y, df = load_data()

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = RandomForestRegressor()
    model.fit(X_train, y_train)

    preds = model.predict(X_test)

    # Evaluation
    r2 = r2_score(y_test, preds)
    mae = mean_absolute_error(y_test, preds)

    print(f"\n📊 R2 Score: {r2}")
    print(f"📉 MAE: {mae}")

    # Feature Importance
    print("\n🧠 Model Learned:")
    for col, imp in zip(X.columns, model.feature_importances_):
        print(f"{col} → {imp:.3f}")

    os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)
    joblib.dump(model, MODEL_PATH)

    print("\n✅ Model saved successfully")