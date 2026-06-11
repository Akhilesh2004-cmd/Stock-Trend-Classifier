from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
import pandas as pd
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

from database import get_db
from models import StockData

router = APIRouter()


# -----------------------------
# CSV REPORT
# -----------------------------
@router.get("/csv/{ticker}")
def generate_csv_report(ticker: str, db: Session = Depends(get_db)):
    df = pd.read_sql(
        db.query(StockData).filter(StockData.ticker == ticker).statement,
        db.bind
    )

    if df.empty:
        raise HTTPException(status_code=404, detail="No stock data found")

    filename = f"{ticker}_report.csv"
    df.to_csv(filename, index=False)
    return FileResponse(filename, media_type="text/csv", filename=filename)


# -----------------------------
# PDF REPORT
# -----------------------------
@router.get("/pdf/{ticker}")
def generate_pdf_report(ticker: str, db: Session = Depends(get_db)):
    df = pd.read_sql(
        db.query(StockData).filter(StockData.ticker == ticker).statement,
        db.bind
    )

    if df.empty:
        raise HTTPException(status_code=404, detail="No stock data found")

    filename = f"{ticker}_report.pdf"
    doc = SimpleDocTemplate(filename)
    styles = getSampleStyleSheet()
    elements = []

    # Title
    elements.append(Paragraph(f"Stock Report: {ticker}", styles['Title']))

    # Add each row
    for _, row in df.iterrows():
        text = f"{row['date']}: Open={row['open']}, Close={row['close']}, MA5={row['ma5']:.2f}, MA20={row['ma20']:.2f}, RSI={row['rsi']:.2f}, Return={row['daily_return']:.4f}"
        elements.append(Paragraph(text, styles['Normal']))

    doc.build(elements)

    return FileResponse(filename, media_type="application/pdf", filename=filename)
