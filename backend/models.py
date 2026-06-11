from sqlalchemy import Column, Integer, String, Float, Date, DateTime, BigInteger
from datetime import datetime

from database import Base


# -----------------------------
# USERS TABLE (Authentication)
# -----------------------------
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=True)
    password = Column(String(255), nullable=False)
    created_on = Column(DateTime, default=datetime.utcnow)


# --------------------------------
# STOCKS DATA TABLE (Core Dataset)
# --------------------------------
class StockData(Base):
    __tablename__ = "stocks_data"

    id = Column(Integer, primary_key=True, index=True)
    ticker = Column(String(20), index=True)
    date = Column(Date)

    open = Column(Float)
    high = Column(Float)
    low = Column(Float)
    close = Column(Float)
    volume = Column(BigInteger)

    # Technical Indicators
    ma5 = Column(Float)
    ma20 = Column(Float)
    rsi = Column(Float)
    daily_return = Column(Float)


# --------------------------------
# PREDICTIONS TABLE (ML Output)
# --------------------------------
class Prediction(Base):
    __tablename__ = "predictions"

    id = Column(Integer, primary_key=True, index=True)
    ticker = Column(String(20), index=True)
    date = Column(Date)

    predicted_trend = Column(String(10))  # Up / Down
    probability = Column(Float)
    model_used = Column(String(50))

    created_at = Column(DateTime, default=datetime.utcnow)


# --------------------------------
# MODEL PERFORMANCE TABLE
# --------------------------------
class ModelPerformance(Base):
    __tablename__ = "model_performance"

    id = Column(Integer, primary_key=True, index=True)
    model_name = Column(String(50))
    accuracy = Column(Float)
    precision = Column(Float)
    recall = Column(Float)
    train_date = Column(DateTime, default=datetime.utcnow)
