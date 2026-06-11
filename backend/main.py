from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database import Base, engine
from routes import auth, stocks, reports, predict_route  # include predict_route

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Stock Price Trend Classifier API",
    description="Backend API for stock trend prediction using ML",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/auth", tags=["Authentication"])
app.include_router(stocks.router, prefix="/stocks", tags=["Stocks"])
app.include_router(reports.router, prefix="/reports", tags=["Reports"])
app.include_router(predict_route.router, prefix="/predict", tags=["Prediction"])  # added

@app.get("/")
def root():
    return {"message": "Stock Price Trend Classifier API is running"}
