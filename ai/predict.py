import pickle
import numpy as np

from tensorflow.keras.models import load_model

model = load_model("trained_model/diabetes_model.keras")

with open("trained_model/scaler.pkl", "rb") as f:
    scaler = pickle.load(f)


def predict_diabetes(data):

    data = np.array(data).reshape(1, -1)

    data = scaler.transform(data)

    probability = float(model.predict(data, verbose=0)[0][0])

    prediction = "High Risk" if probability >= 0.5 else "Low Risk"

    confidence = round(probability * 100, 2)

    if prediction == "Low Risk":
        confidence = round((1 - probability) * 100, 2)

    return prediction, confidence