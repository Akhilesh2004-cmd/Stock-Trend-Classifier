import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score
from sqlalchemy.orm import Session

from models import ModelPerformance
# Save model inside ml folder
MODEL_PATH = "backend/ml/model.pkl"


def train_model(df: pd.DataFrame, db: Session):
    """
    Trains a Random Forest classifier to predict stock trend.
    Saves model to disk and stores performance metrics in DB.
    """

    # Features and target
    features = ["ma5", "ma20", "rsi", "daily_return"]

    X = df[features]
    y = (df["daily_return"].shift(-1) > 0).astype(int)

    # Remove last row (target becomes NaN)
    X = X.iloc[:-1]
    y = y.iloc[:-1]

    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Train model
    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42
    )
    model.fit(X_train, y_train)

    # Predictions
    y_pred = model.predict(X_test)

    # Metrics
    accuracy = accuracy_score(y_test, y_pred)
    precision = precision_score(y_test, y_pred)
    recall = recall_score(y_test, y_pred)

    # Save model
    joblib.dump(model, MODEL_PATH)

    # Store metrics in DB
    performance = ModelPerformance(
        model_name="RandomForestClassifier",
        accuracy=accuracy,
        precision=precision,
        recall=recall
    )

    db.add(performance)
    db.commit()

    return {
        "accuracy": accuracy,
        "precision": precision,
        "recall": recall
    }

