import pickle
import numpy as np

model = pickle.load(open("models/model.pkl", "rb"))

def calculate_risk(age, bp, cholesterol, smoking):

    smoking_val = 1 if smoking == "yes" else 0

    # Example input (adjust based on dataset columns)
    input_data = np.array([[age, bp, cholesterol, smoking_val]])

    prediction = model.predict_proba(input_data)[0][1]

    risk = int(prediction * 100)

    if risk < 30:
        level = "Low Risk"
    elif risk < 70:
        level = "Moderate Risk"
    else:
        level = "High Risk"

    risks = []
    precautions = []

    if bp > 140:
        risks.append("High Blood Pressure")
        precautions.append("Reduce salt intake")

    if cholesterol > 200:
        risks.append("High Cholesterol")
        precautions.append("Avoid oily food")

    if smoking == "yes":
        risks.append("Smoking")
        precautions.append("Quit smoking")

    return risk, level, risks, precautions