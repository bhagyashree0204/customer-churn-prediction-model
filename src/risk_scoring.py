def assign_risk_score(df):
    df["risk_score"] = (df["churn_probability"] * 100).round(2)

    def risk_level(score):
        if score < 30:
            return "Low Risk"
        elif score < 60:
            return "Medium Risk"
        elif score < 80:
            return "High Risk"
        else:
            return "Critical Risk"

    df["risk_level"] = df["risk_score"].apply(risk_level)

    return df