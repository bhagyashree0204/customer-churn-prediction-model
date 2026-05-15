def generate_recommendations(df):
    def recommend(row):
        if row["risk_level"] == "Critical Risk":
            return "Offer discount, priority support, and retention call"
        elif row["risk_level"] == "High Risk":
            return "Send personalized offer and improve service experience"
        elif row["risk_level"] == "Medium Risk":
            return "Send engagement campaign and loyalty benefits"
        else:
            return "Maintain normal customer engagement"

    df["retention_recommendation"] = df.apply(recommend, axis=1)

    return df