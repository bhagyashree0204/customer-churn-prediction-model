import pandas as pd
import numpy as np
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder

np.random.seed(42)

# Generate synthetic dataset
df = pd.DataFrame({
    "Age": np.random.randint(18, 70, 3000),
    "Tenure_Months": np.random.randint(1, 72, 3000),
    "Monthly_Charges": np.random.randint(300, 7000, 3000),
    "Usage_GB": np.random.randint(5, 700, 3000),
    "Support_Calls": np.random.randint(0, 12, 3000),
    "Complaints": np.random.randint(0, 8, 3000),
    "Satisfaction": np.random.randint(1, 10, 3000),
    "Contract": np.random.choice(["Monthly", "One Year", "Two Year"], 3000),
})

# Churn logic
df["Churn"] = (
    (df["Complaints"] > 4) |
    (df["Support_Calls"] > 7) |
    (df["Monthly_Charges"] > 5000) |
    (df["Satisfaction"] < 4)
).astype(int)

# Encode contract
encoder = LabelEncoder()
df["Contract"] = encoder.fit_transform(df["Contract"])

X = df.drop("Churn", axis=1)
y = df["Churn"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)

model.fit(X_train, y_train)

accuracy = model.score(X_test, y_test)

print(f"Model Accuracy: {accuracy:.2f}")

# Save model
joblib.dump(model, "customer_churn_model.pkl")

print("Model saved successfully!")