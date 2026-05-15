import pandas as pd


def generate_predictions(model, X_test, feature_names):
    churn_probability = model.predict_proba(X_test)[:, 1]
    churn_prediction = model.predict(X_test)

    prediction_df = pd.DataFrame(X_test, columns=feature_names)
    prediction_df["churn_probability"] = churn_probability
    prediction_df["predicted_churn"] = churn_prediction

    return prediction_df