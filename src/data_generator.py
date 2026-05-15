import numpy as np
import pandas as pd


def generate_customer_data(n_customers=5000):
    np.random.seed(42)

    df = pd.DataFrame({
        "customer_id": range(1, n_customers + 1),
        "age": np.random.randint(18, 75, n_customers),
        "tenure_months": np.random.randint(1, 84, n_customers),
        "monthly_charges": np.random.randint(300, 7000, n_customers),
        "total_usage_gb": np.random.randint(1, 700, n_customers),
        "support_calls": np.random.randint(0, 15, n_customers),
        "complaints": np.random.randint(0, 8, n_customers),
        "satisfaction_score": np.random.randint(1, 11, n_customers),
        "contract_type": np.random.choice(["Monthly", "One Year", "Two Year"], n_customers),
        "payment_method": np.random.choice(["UPI", "Credit Card", "Debit Card", "Net Banking"], n_customers),
        "internet_service": np.random.choice(["Fiber", "DSL", "5G", "None"], n_customers),
        "paperless_billing": np.random.choice(["Yes", "No"], n_customers)
    })

    churn_probability = (
        0.25 * (df["complaints"] > 4).astype(int)
        + 0.20 * (df["support_calls"] > 7).astype(int)
        + 0.20 * (df["satisfaction_score"] < 5).astype(int)
        + 0.15 * (df["contract_type"] == "Monthly").astype(int)
        + 0.10 * (df["monthly_charges"] > 4500).astype(int)
        + 0.10 * (df["tenure_months"] < 12).astype(int)
    )

    df["churn"] = (churn_probability > 0.45).astype(int)

    return df