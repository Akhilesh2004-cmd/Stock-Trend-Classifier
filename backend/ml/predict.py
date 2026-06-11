import joblib
import numpy as np

MODEL_PATH = "model.pkl"


def predict(features: list):
    """
    Predicts next-day stock trend using the trained model.
    
    Parameters:
    - features: list of [ma5, ma20, rsi, daily_return]

    Returns:
    - trend: 'Up' or 'Down'
    - probability: probability of trend being 'Up'
    """

    # Load model
    model = joblib.load(MODEL_PATH)

    # Ensure features are in correct shape
    features_array = np.array(features).reshape(1, -1)

    # Predict probability
    prob_up = model.predict_proba(features_array)[0][1]

    # Determine trend
    trend = "Up" if prob_up > 0.5 else "Down"

    return trend, prob_up
