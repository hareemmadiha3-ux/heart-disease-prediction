import os
import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# 🔹 Get base directory (same as train.py)
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# 🔹 Dataset path
data_path = os.path.join(base_dir, "data", "raw", "heart.csv")

# 🔹 Model path
model_path = os.path.join(base_dir, "model", "model.pkl")

# 🔹 Load dataset
data = pd.read_csv(data_path)

# 🔹 Split features and target
X = data.drop("target", axis=1)
y = data["target"]

# 🔹 Train-test split
_, X_test, _, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 🔹 Load trained model
model = pickle.load(open(model_path, "rb"))

# 🔹 Predict
pred = model.predict(X_test)

# 🔹 Evaluation metrics
print("Accuracy:", accuracy_score(y_test, pred))

print("\nClassification Report:\n")
print(classification_report(y_test, pred))

print("\nConfusion Matrix:\n")
print(confusion_matrix(y_test, pred))