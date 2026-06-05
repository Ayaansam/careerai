from pathlib import Path

import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder


BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_PATH = BASE_DIR / "dataset" / "career_dataset.csv"
MODEL_DIR = BASE_DIR / "ml_model"


def main():
    dataframe = pd.read_csv(DATASET_PATH)
    dataframe = dataframe.drop_duplicates().dropna()

    encoders = {}
    for column in ["Interest"]:
        encoder = LabelEncoder()
        dataframe[column] = encoder.fit_transform(dataframe[column])
        encoders[column] = encoder

    target_encoder = LabelEncoder()
    dataframe["Career_Domain"] = target_encoder.fit_transform(dataframe["Career_Domain"])
    encoders["Career_Domain"] = target_encoder

    features = dataframe.drop(columns=["Career_Domain"])
    target = dataframe["Career_Domain"]
    x_train, x_test, y_train, y_test = train_test_split(
        features, target, test_size=0.2, random_state=42, stratify=target
    )

    model = RandomForestClassifier(
        n_estimators=350, max_depth=14, min_samples_leaf=2, random_state=42, class_weight="balanced"
    )
    model.fit(x_train, y_train)
    predictions = model.predict(x_test)

    # -------------------------------
    # Confusion Matrix Generation
    # -------------------------------
    from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay
    import matplotlib.pyplot as plt

    cm = confusion_matrix(y_test, predictions)

    disp = ConfusionMatrixDisplay(
        confusion_matrix=cm,
        display_labels=target_encoder.classes_
    )

    disp.plot(xticks_rotation=45)

    plt.title("Random Forest Career Prediction Confusion Matrix")

    plt.savefig(
        MODEL_DIR / "confusion_matrix.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()

    # -------------------------------
    # Existing Metrics
    # -------------------------------

    print(f"Accuracy: {accuracy_score(y_test, predictions):.4f}")
    print("Classification Report:")
    print(
        classification_report(
            y_test,
            predictions,
            target_names=target_encoder.classes_,
            zero_division=0,
        )
    )

    joblib.dump(model, MODEL_DIR / "career_model.pkl")
    joblib.dump(encoders, MODEL_DIR / "encoders.pkl")
    print("Saved career_model.pkl and encoders.pkl")


if __name__ == "__main__":
    main()
