import os

from src.data_generator import generate_customer_data
from src.preprocessing import preprocess_data
from src.train import train_models
from src.evaluate import evaluate_model
from src.predict import generate_predictions
from src.risk_scoring import assign_risk_score
from src.recommendations import generate_recommendations


def main():

    print("Starting Customer Churn MLOps Pipeline...")

    # Create folders automatically
    folders = [
        "data",
        "data/synthetic",
        "models",
        "outputs",
        "images"
    ]

    for folder in folders:
        os.makedirs(folder, exist_ok=True)

    # Generate synthetic dataset
    df = generate_customer_data(n_customers=5000)

    # Save dataset
    df.to_csv("data/synthetic/customer_data.csv", index=False)

    # Preprocessing
    X_train, X_test, y_train, y_test, feature_names = preprocess_data(df)

    # Train models
    best_model, metrics = train_models(
        X_train,
        y_train,
        X_test,
        y_test
    )

    # Evaluate model
    evaluate_model(best_model, X_test, y_test)

    # Generate predictions
    predictions = generate_predictions(
        best_model,
        X_test,
        feature_names
    )

    # Assign risk score
    predictions = assign_risk_score(predictions)

    # Generate recommendations
    predictions = generate_recommendations(predictions)

    # Save predictions
    predictions.to_csv(
        "outputs/predictions.csv",
        index=False
    )

    print("Pipeline completed successfully!")


if __name__ == "__main__":
    main()