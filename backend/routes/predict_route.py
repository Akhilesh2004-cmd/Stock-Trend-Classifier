from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from pydantic import BaseModel
from auth import get_current_user
from ml.predict import predict as model_predict
import yfinance as yf

router = APIRouter()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


class TickerInput(BaseModel):
    ticker: str


@router.post("/predict")  # final route: /predict/predict
def predict_stock(data: TickerInput, user=Depends(get_current_user)):
    ticker = data.ticker.upper()

    # Fetch last 30 days of stock data
    try:
        stock_data = yf.download(ticker, period="30d", interval="1d")
        if stock_data.empty:
            raise ValueError("Ticker data not found")
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

    # Compute features
    try:
        close = stock_data["Close"]
        ma5 = close.rolling(5).mean().iloc[-1]
        ma20 = close.rolling(20).mean().iloc[-1]
        daily_return = (close.iloc[-1] - close.iloc[-2]) / close.iloc[-2]
        delta = close.diff()
        gain = delta.clip(lower=0)
        loss = -delta.clip(upper=0)
        avg_gain = gain.rolling(14).mean().iloc[-1]
        avg_loss = loss.rolling(14).mean().iloc[-1]
        rsi = 100 - (100 / (1 + avg_gain / avg_loss))
        features = [ma5, ma20, rsi, daily_return]
    except Exception as e:
        raise HTTPException(status_code=500, detail="Failed to compute features: " + str(e))

    # ML prediction
    try:
        trend, probability = model_predict(features)
    except Exception as e:
        raise HTTPException(status_code=500, detail="Prediction failed: " + str(e))

    return {"ticker": ticker, "trend": trend, "probability": probability}
