import streamlit as st
import requests
import pandas as pd
import time

# --- Dashboard Title ---
st.title("📊 Real-Time Data Analytics Dashboard")

# --- Sidebar Filters ---
st.sidebar.header("Filters")
city = st.sidebar.text_input("Enter City:", "New Delhi,IN")
stock_symbol = st.sidebar.text_input("Enter Stock Symbol:", "MSFT")
crypto_coin = st.sidebar.text_input("Enter Crypto Coin:", "bitcoin")

# --- Weather Data (OpenWeatherMap) ---
API_KEY = "d6bcb3fb676d4438fd85f65ddf245c9f"   # your valid API key
weather_url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
weather_data = requests.get(weather_url).json()

if "main" in weather_data:
    temperature = weather_data['main']['temp']
else:
    st.error(f"⚠️ Weather data not available: {weather_data}")
    temperature = None

# --- Stock Data (Alpha Vantage) ---
stock_url = f"https://www.alphavantage.co/query?function=GLOBAL_QUOTE&symbol={stock_symbol}&apikey=demo"
stock_data = requests.get(stock_url).json()

if "Global Quote" in stock_data and "05. price" in stock_data["Global Quote"]:
    stock_price = stock_data['Global Quote']['05. price']
else:
    st.error(f"⚠️ Stock data not available: {stock_data}")
    stock_price = None

# --- Crypto Data (CoinGecko) ---
crypto_url = f"https://api.coingecko.com/api/v3/simple/price?ids={crypto_coin}&vs_currencies=usd"
crypto_data = requests.get(crypto_url).json()

if crypto_coin in crypto_data and "usd" in crypto_data[crypto_coin]:
    crypto_price = crypto_data[crypto_coin]['usd']
else:
    st.error(f"⚠️ Crypto data not available: {crypto_data}")
    crypto_price = None

# --- Display Metrics ---
col1, col2, col3 = st.columns(3)

with col1:
    if temperature is not None:
        st.metric(f"Temperature ({city})", f"{temperature} °C")

with col2:
    if stock_price is not None:
        st.metric(f"{stock_symbol} Stock Price", f"${stock_price}")

with col3:
    if crypto_price is not None:
        st.metric(f"{crypto_coin.capitalize()} Price", f"${crypto_price}")

# --- Alerts ---
if temperature and temperature > 40:
    st.warning("🔥 Heat alert! Temperature above 40°C")

if stock_price and float(stock_price) < 300:
    st.warning(f"📉 {stock_symbol} dropped below $300")

if crypto_price and float(crypto_price) > 70000:
    st.warning("🚨 Bitcoin crossed $70K!")

# --- Current Data Chart ---
df = pd.DataFrame({
    "Temperature (°C)": [temperature],
    "Stock Price ($)": [float(stock_price) if stock_price else None],
    "Crypto Price ($)": [crypto_price]
}, index=[time.strftime("%H:%M:%S")])

st.subheader("📊 Current Data Snapshot")
st.line_chart(df)

# --- Weather Forecast (5-Day) ---
forecast_url = f"http://api.openweathermap.org/data/2.5/forecast?q={city}&appid={API_KEY}&units=metric"
forecast_data = requests.get(forecast_url).json()
forecast_list = forecast_data.get("list", [])

if forecast_list:
    forecast_df = pd.DataFrame({
        "Time": [item["dt_txt"] for item in forecast_list],
        "Temp (°C)": [item["main"]["temp"] for item in forecast_list]
    })
    st.subheader("🌦️ 5-Day Weather Forecast")
    st.line_chart(forecast_df.set_index("Time"))

# --- Stock History (Daily Trend) ---
stock_history_url = f"https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol={stock_symbol}&apikey=demo"
stock_history = requests.get(stock_history_url).json()

if "Time Series (Daily)" in stock_history:
    daily_data = stock_history["Time Series (Daily)"]
    stock_df = pd.DataFrame({
        "Date": list(daily_data.keys()),
        "Close Price": [float(daily_data[date]["4. close"]) for date in daily_data.keys()]
    })
    stock_df = stock_df.sort_values("Date")
    st.subheader(f"📈 {stock_symbol} Daily Stock Trend")
    st.line_chart(stock_df.set_index("Date"))

# --- Crypto History (7-Day Trend) ---
crypto_history_url = f"https://api.coingecko.com/api/v3/coins/{crypto_coin}/market_chart?vs_currency=usd&days=7"
crypto_history = requests.get(crypto_history_url).json()
prices = crypto_history.get("prices", [])

if prices:
    crypto_df = pd.DataFrame(prices, columns=["Timestamp", "Price"])
    crypto_df["Timestamp"] = pd.to_datetime(crypto_df["Timestamp"], unit="ms")
    st.subheader(f"💰 {crypto_coin.capitalize()} 7-Day Trend")
    st.area_chart(crypto_df.set_index("Timestamp"))

# --- Auto-Refresh every 60 seconds ---
st.sidebar.info("⏳ Dashboard auto-refreshes every 60 seconds")
time.sleep(60)
st.experimental_rerun()
