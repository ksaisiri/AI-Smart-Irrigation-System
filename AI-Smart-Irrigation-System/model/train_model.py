import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import pickle

# Create sample farm dataset
np.random.seed(42)
data = {
    "soil_moisture": np.random.randint(10, 90, 500),
    "temperature": np.random.randint(20, 42, 500),
    "humidity": np.random.randint(25, 90, 500),
    "rainfall": np.random.randint(0, 60, 500),
}
df = pd.DataFrame(data)

# Label: 1 = Irrigation Needed, 0 = Not Needed
df["irrigation_needed"] = (
    (df["soil_moisture"] < 40) &
    (df["rainfall"] < 20)
).astype(int)

print(df.head())
df.to_csv("data/farm_data.csv", index=False)

X = df[["soil_moisture", "temperature", "humidity", "rainfall"]]
y = df["irrigation_needed"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

pred = model.predict(X_test)
print("Model Accuracy:", accuracy_score(y_test, pred))

with open("model/irrigation_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model saved successfully")