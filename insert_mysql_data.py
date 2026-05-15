import mysql.connector
import numpy as np
import pandas as pd

# -----------------------------
# MySQL Connection
# -----------------------------
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",   # change this
    database="customer_churn_db"
)

cursor = conn.cursor()

# -----------------------------
# Create Table Safely
# -----------------------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    customer_id INT PRIMARY KEY,
    age INT,
    tenure_months INT,
    monthly_charges DOUBLE,
    usage_gb DOUBLE,
    support_calls INT,
    complaints INT,
    satisfaction INT,
    contract VARCHAR(50),
    region VARCHAR(50),
    churn_probability DOUBLE,
    risk_score DOUBLE,
    predicted_churn INT,
    revenue_at_risk DOUBLE,
    risk_level VARCHAR(50),
    month VARCHAR(20)
)
""")

# -----------------------------
# Generate Synthetic Data
# -----------------------------
np.random.seed(42)

df = pd.DataFrame({
    "customer_id": range(1, 2001),
    "age": np.random.randint(18, 70, 2000),
    "tenure_months": np.random.randint(1, 72, 2000),
    "monthly_charges": np.random.randint(300, 7000, 2000),
    "usage_gb": np.random.randint(5, 700, 2000),
    "support_calls": np.random.randint(0, 12, 2000),
    "complaints": np.random.randint(0, 8, 2000),
    "satisfaction": np.random.randint(1, 10, 2000),
    "contract": np.random.choice(["Monthly", "One Year", "Two Year"], 2000),
    "region": np.random.choice(["North", "South", "East", "West"], 2000),
    "month": np.random.choice(
        ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug"],
        2000
    )
})

# -----------------------------
# Churn Logic
# -----------------------------
df["churn_probability"] = (
    0.25 * (df["complaints"] / 8)
    + 0.20 * (df["support_calls"] / 12)
    + 0.20 * ((10 - df["satisfaction"]) / 10)
    + 0.20 * (df["monthly_charges"] / 7000)
    + 0.15 * ((72 - df["tenure_months"]) / 72)
)

df["risk_score"] = (df["churn_probability"] * 100).round(2)
df["predicted_churn"] = (df["risk_score"] > 55).astype(int)
df["revenue_at_risk"] = df["monthly_charges"] * df["predicted_churn"]

def risk_level(score):
    if score >= 80:
        return "Critical"
    elif score >= 60:
        return "High"
    elif score >= 30:
        return "Medium"
    return "Low"

df["risk_level"] = df["risk_score"].apply(risk_level)

# -----------------------------
# Clear Old Data
# -----------------------------
cursor.execute("DELETE FROM customers")

# -----------------------------
# Insert Data Safely
# -----------------------------
insert_query = """
INSERT INTO customers (
    customer_id,
    age,
    tenure_months,
    monthly_charges,
    usage_gb,
    support_calls,
    complaints,
    satisfaction,
    contract,
    region,
    churn_probability,
    risk_score,
    predicted_churn,
    revenue_at_risk,
    risk_level,
    month
)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
"""

for _, row in df.iterrows():
    values = (
        int(row["customer_id"]),
        int(row["age"]),
        int(row["tenure_months"]),
        float(row["monthly_charges"]),
        float(row["usage_gb"]),
        int(row["support_calls"]),
        int(row["complaints"]),
        int(row["satisfaction"]),
        str(row["contract"]),
        str(row["region"]),
        float(row["churn_probability"]),
        float(row["risk_score"]),
        int(row["predicted_churn"]),
        float(row["revenue_at_risk"]),
        str(row["risk_level"]),
        str(row["month"])
    )

    cursor.execute(insert_query, values)

conn.commit()

cursor.close()
conn.close()

print("✅ Synthetic customer churn data inserted into MySQL successfully!")
print("✅ Total records inserted:", len(df))