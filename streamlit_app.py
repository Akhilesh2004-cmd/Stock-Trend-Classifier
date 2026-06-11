import streamlit as st
import requests

API_BASE = "http://localhost:8000"

st.set_page_config(page_title="Stock Trend Classifier", layout="centered")

st.title("📈 Stock Price Trend Classifier")

ticker = st.text_input("Enter Stock Ticker (e.g. AAPL, TCS.NS)")

if st.button("Predict"):
    if not ticker:
        st.warning("Please enter a stock ticker")
    else:
        with st.spinner("Predicting..."):
            response = requests.post(f"{API_BASE}/stocks/predict/{ticker}")
            if response.status_code == 200:
                data = response.json()
                st.success(f"Trend: {data['predicted_trend']}")
                st.write(f"Probability: {data['probability'] * 100:.2f}%")
            else:
                st.error("Prediction failed")
