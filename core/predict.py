import pickle

model = pickle.load(open("models/model.pkl", "rb"))

def predict_risk(features):
    prob = model.predict_proba([features])[0][1]
    return int(prob * 100)