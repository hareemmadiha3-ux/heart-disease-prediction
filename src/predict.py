import pickle
import os

# get project folder
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# load model from ROOT
model_path = os.path.join(base_dir, "model.pkl")

model = pickle.load(open(model_path, "rb"))

def predict_risk(features):
    prob = model.predict_proba([features])[0][1]
    risk = int(prob * 100)

    if risk < 30:
        level = "Low"
    elif risk < 70:
        level = "Moderate"
    else:
        level = "High"

    return risk, level