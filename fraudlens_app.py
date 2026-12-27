import pandas as pd
from sklearn.ensemble import RandomForestClassifier

def score_transactions(rows: list[dict]) -> pd.DataFrame:
    train_df = pd.DataFrame([
        {"amount": 40, "hour": 14, "is_international": 0, "is_fraud": 0},
        {"amount": 95, "hour": 18, "is_international": 0, "is_fraud": 0},
        {"amount": 420, "hour": 2, "is_international": 1, "is_fraud": 1},
        {"amount": 850, "hour": 1, "is_international": 1, "is_fraud": 1},
    ])
    X_train = train_df[["amount", "hour", "is_international"]]
    y_train = train_df["is_fraud"]

    model = RandomForestClassifier(n_estimators=50, random_state=42)
    model.fit(X_train, y_train)

    df = pd.DataFrame(rows)
    df["fraud_probability"] = model.predict_proba(df[["amount", "hour", "is_international"]])[:, 1]
    return df

if __name__ == "__main__":
    sample = [
        {"amount": 350, "hour": 2, "is_international": 1},
        {"amount": 55, "hour": 15, "is_international": 0},
    ]
    print(score_transactions(sample))
