import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    roc_auc_score
)


def evaluate_model(model, X_test, y_test):
    # Predictions
    y_pred = model.predict(X_test)

    # Probabilities
    y_prob = model.predict_proba(X_test)[:, 1]

    # Metrics
    accuracy = accuracy_score(y_test, y_pred)
    roc_auc = roc_auc_score(y_test, y_prob)

    print("\nModel Evaluation")
    print("=" * 50)

    print(f"Accuracy Score: {accuracy:.4f}")
    print(f"ROC-AUC Score: {roc_auc:.4f}")

    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))

    # Save report
    report_path = "outputs/business_report.txt"

    with open(report_path, "w") as file:
        file.write("Customer Churn Model Evaluation\n")
        file.write("=" * 50 + "\n\n")

        file.write(f"Accuracy Score: {accuracy:.4f}\n")
        file.write(f"ROC-AUC Score: {roc_auc:.4f}\n\n")

        file.write("Classification Report:\n")
        file.write(classification_report(y_test, y_pred))

    # Confusion Matrix
    cm = confusion_matrix(y_test, y_pred)

    plt.figure(figsize=(6, 5))

    sns.heatmap(
        cm,
        annot=True,
        fmt="d",
        cmap="Blues"
    )

    plt.title("Confusion Matrix")
    plt.xlabel("Predicted")
    plt.ylabel("Actual")

    plt.savefig("images/confusion_matrix.png")

    plt.close()

    print("\nEvaluation completed successfully!")

    return {
        "accuracy": accuracy,
        "roc_auc": roc_auc
    }