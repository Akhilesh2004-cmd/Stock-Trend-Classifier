from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import yfinance as yf

from database import get_db
from models import StockData, Prediction
from ml.indicators import calculate_indicators
from ml.predict import predict

router = APIRouter()


# -----------------------------
# FETCH STOCK DATA + PREDICT
# -----------------------------
@router.post("/predict/{ticker}")
def fetch_and_predict(ticker: str, db: Session = Depends(get_db)):
    """
    Fetch stock data from Yahoo Finance, calculate indicators,
    predict next-day trend, store results in DB.
    """

    # Fetch historical stock data (last 6 months)
    try:
        df = yf.download(ticker, period="6mo")
    except Exception:
        raise HTTPException(status_code=400, detail="Failed to fetch stock data")

    if df.empty:
        raise HTTPException(status_code=404, detail="No data found for ticker")

    # Calculate technical indicators
    df_ind = calculate_indicators(df)

    # Store latest data in DB
    for _, row in df_ind.iterrows():
        existing = db.query(StockData).filter(
            StockData.ticker == ticker,
            StockData.date == row.name
        ).first()
        if not existing:
            stock_row = StockData(
                ticker=ticker,
                date=row.name,
                open=row["open"],
                high=row["high"],
                low=row["low"],
                close=row["close"],
                volume=row["volume"],
                ma5=row["ma5"],
                ma20=row["ma20"],
                rsi=row["rsi"],
                daily_return=row["daily_return"]
            )
            db.add(stock_row)
    db.commit()

    # Take latest row for prediction
    latest = df_ind.iloc[-1]
    features = [latest["ma5"], latest["ma20"], latest["rsi"], latest["daily_return"]]

    trend, probability = predict(features)

    # Store prediction in DB
    prediction_row = Prediction(
        ticker=ticker,
        date=latest.name,
        predicted_trend=trend,
        probability=probability,
        model_used="RandomForestClassifier"
    )
    db.add(prediction_row)
    db.commit()
    db.refresh(prediction_row)

    return {
        "ticker": ticker,
        "date": str(latest.name.date()),
        "predicted_trend": trend,
        "probability": round(probability, 4)
    }
