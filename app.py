import streamlit as st
import yfinance as yf

st.title("📈 Real-Time Stock Market Dashboard")

stock_symbol = st.text_input("Enter Stock Symbol", "AAPL")

data = yf.download(stock_symbol, period="1mo")

st.subheader("Stock Data")
st.write(data)

st.subheader("Closing Price Chart")
st.line_chart(data["Close"])

st.subheader("Highest Closing Price")
st.write(data["Close"].max())

st.subheader("Lowest Closing Price")
st.write(data["Close"].min())
