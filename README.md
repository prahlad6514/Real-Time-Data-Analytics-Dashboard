                                              📊 Real-Time Data Analytics Dashboard

🔹 Project Overview
     This project is a real-time monitoring dashboard built with Python and Streamlit. It continuously fetches live data from multiple APIs and displays insights in       a user-friendly interface.
    It simulates real-world monitoring systems used in finance, weather forecasting, and cryptocurrency tracking.

🔹 Data Sources

   🌦️ Weather → OpenWeatherMap API

   💹  Stocks → Alpha Vantage API

  💰 Cryptocurrency → CoinGecko API

🔹 Features
  ✅ Fetch live data (weather, stock, crypto)

  ✅ Auto-refresh every 60 seconds

  ✅ Sidebar filters for city, stock symbol, and crypto coin

  ✅ Alerts when thresholds are crossed (e.g., Bitcoin > $70K, temperature > 40°C)

  ✅ Charts for:

      Current snapshot
 
       5-day weather forecast

      Daily stock trend

      7-day crypto trend


🔹 Tech Stack
    Python → requests, pandas, time

    Streamlit → for interactive dashboard

    APIs → OpenWeatherMap, Alpha Vantage, CoinGecko

    🔹 How to Run
           Clone the repository:
           
                 git clone <your-repo-url>
                 cd Real-Time-Data-Analytics-Dashboard
      
          Install dependencies:

                pip install streamlit requests pandas

           Run the dashboard:

                streamlit run dashboard.py
                
          Open in browser at http://localhost:8501.

🔹 Outcome
This project demonstrates how to build a real-time analytics system that handles live data streams and provides instant insights — similar to dashboards used in industry.
