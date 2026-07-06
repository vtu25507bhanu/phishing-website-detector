import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
from preprocess import extract_features, FEATURE_NAMES

def main():
    df = pd.read_csv("data/phishing.csv")
    df = df.dropna(subset=["url", "label"])

    print("Extracting features from", len(df), "URLs...")
    X = pd.DataFrame([extract_features(u) for u in df["url"]], columns=FEATURE_NAMES)
    y = df["label"].astype(int)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    model = RandomForestClassifier(
        n_estimators=300, max_depth=20, random_state=42, n_jobs=-1
    )
    model.fit(X_train, y_train)

    preds = model.predict(X_test)
    print("Accuracy:", accuracy_score(y_test, preds))
    print(classification_report(y_test, preds))

    joblib.dump(model, "models/phishing_model.pkl")
    print("Model saved to models/phishing_model.pkl")

if __name__ == "__main__":
    main()