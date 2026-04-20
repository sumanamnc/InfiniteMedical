import numpy as np
from sklearn.ensemble import IsolationForest
import joblib
import os

MODEL_PATH = "app/models/anomaly_model.pkl"


class AnomalyModel:
    def __init__(self):
        self.model = IsolationForest(
            n_estimators=200,
            contamination=0.2,   # better detection
            random_state=42
        )

    def train(self, X):
        self.model.fit(X)
        joblib.dump(self.model, MODEL_PATH)

    def load(self):
        if os.path.exists(MODEL_PATH):
            self.model = joblib.load(MODEL_PATH)
        else:
            raise Exception("Model not trained yet!")

    def predict(self, X):
        preds = self.model.predict(X)
        return ["Anomaly" if p == -1 else "Normal" for p in preds]

