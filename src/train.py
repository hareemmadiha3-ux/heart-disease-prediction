import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import pickle

# Load data
import os
import pandas as pd

# Get project root path
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Create correct path to dataset
file_path = os.path.join(base_dir, "data", "raw", "heart.csv")

# Load dataset
data = pd.read_csv(file_path)

print(data.head())  # check if loaded

X = data.drop("target", axis=1)
y = data["target"]

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Test
pred = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, pred))

# Save model
pickle.dump(model, open("model/model.pkl", "wb"))

print("Model saved!")