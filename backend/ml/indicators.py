import pandas as pd
import numpy as np


def calculate_indicators(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculates technical indicators required for ML prediction.
    Indicators:
    - MA5
    - MA20
    - RSI
    - Daily Return
    """

    # Ensure column names are standard
    df = df.copy()
    df.columns = [c.lower() for c in df.columns]

    # Moving Averages
    df["ma5"] = df["close"].rolling(window=5).mean()
    df["ma20"] = df["close"].rolling(window=20).mean()

    # Daily Return
    df["daily_return"] = df["close"].pct_change()

    # RSI Calculation (14-day)
    delta = df["close"].diff()
    gain = np.where(delta > 0, delta, 0)
    loss = np.where(delta < 0, -delta, 0)

    gain_rolling = pd.Series(gain).rolling(window=14).mean()
    loss_rolling = pd.Series(loss).rolling(window=14).mean()

    rs = gain_rolling / loss_rolling
    df["rsi"] = 100 - (100 / (1 + rs))

    # Drop rows with NaN values caused by rolling calculations
    df = df.dropna()

    return df
