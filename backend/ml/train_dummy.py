import pandas as pd
from sqlalchemy.orm import Session

from database import get_db
from ml.train import train_model


def main():
    # Create dummy stock indicator data
    data = {
        "ma5": [100, 101, 102, 103, 104, 105],
        "ma20": [98, 99, 100, 101, 102, 103],
        "rsi": [45, 50, 55, 60, 58, 62],
        "daily_return": [0.01, -0.02, 0.03, 0.01, -0.01, 0.02],
    }

    df = pd.DataFrame(data)

    # Get DB session
    db: Session = next(get_db())

    # Train model
    performance = train_model(df, db)

    print("✅ Model trained successfully")
    print("Accuracy:", performance["accuracy"])
    print("Precision:", performance["precision"])
    print("Recall:", performance["recall"])


if __name__ == "__main__":
    main()
