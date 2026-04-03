#!/usr/bin/env python
# coding: utf-8

# In[1]:


import streamlit as st
import pandas as pd
import requests

# Page Config
st.set_page_config(page_title='Crypto Dashboard', layout='wide')

# Title
st.title('🚀 Crypto Market Dashboard')

# -------------------------------
# Data Fetch Function
# -------------------------------
def get_crypto_data():
    url = "https://api.coingecko.com/api/v3/coins/markets"

    params = {
        "vs_currency": "usd",
        "order": "market_cap_desc",
        "per_page": 10,
        "page": 1
    }

    response = requests.get(url, params=params)
    data = response.json()

    df = pd.DataFrame(data)[[
        "name",
        "current_price",
        "price_change_percentage_24h",
        "total_volume"
    ]]

    # Clean column names
    df.columns = ["Coin", "Price", "24h Change (%)", "Volume"]

    return df


# -------------------------------
# Load Data
# -------------------------------
crypto_df = get_crypto_data()

st.subheader("📋 Market Data")
st.dataframe(crypto_df)


# -------------------------------
# KPI Section
# -------------------------------
st.subheader("📊 Key Market Metrics")

col1, col2, col3 = st.columns(3)

# Best performer (MAX change)
best_coin = crypto_df.loc[crypto_df["24h Change (%)"].idxmax()]

# Worst performer (MIN change)
worst_coin = crypto_df.loc[crypto_df["24h Change (%)"].idxmin()]

# Average market change
avg_change = crypto_df["24h Change (%)"].mean()

# Display KPIs
col1.metric(
    "🏆 Best Performer",
    best_coin["Coin"],
    f"{best_coin['24h Change (%)']:.2f}%"
)

col2.metric(
    "📉 Worst Performer",
    worst_coin["Coin"],
    f"{worst_coin['24h Change (%)']:.2f}%"
)

col3.metric(
    "📊 Avg Market Change",
    f"{avg_change:.2f}%"
)


# -------------------------------
# Top Gainers & Losers
# -------------------------------
st.subheader("📈 Top Gainers & Losers")

gainers = crypto_df.sort_values(by="24h Change (%)", ascending=False).head(3)
losers = crypto_df.sort_values(by="24h Change (%)").head(3)

col1, col2 = st.columns(2)

with col1:
    st.write("### 🟢 Top Gainers")
    st.dataframe(gainers)

with col2:
    st.write("### 🔴 Top Losers")
    st.dataframe(losers)
    
#--------------------------------
# Volatility column
#--------------------------------
st.subheader("Volatility")
crypto_df["Volatility"] = crypto_df["Price"] * (crypto_df["24h Change (%)"] / 100)
def classify_volatility(x):
    if abs(x) > 5:
        return "High"
    elif abs(x) > 2:
        return "Medium"
    else:
        return "Low"
crypto_df["Volatility Level"] = crypto_df["24h Change (%)"].apply(classify_volatility)
high_vol = crypto_df[crypto_df["Volatility Level"] == "High"]

if not high_vol.empty:
    st.write(f"⚠️ High volatility detected in {len(high_vol)} coins — potential risk & opportunity.")




st.dataframe(crypto_df.style.format({
    "Price": "{:.2f}",
    "24h Change (%)": "{:.2f}",
    "Volume": "{:,.0f}"
}))

st.subheader("📊 Volatility Overview")

high_vol_count = len(crypto_df[crypto_df["Volatility Level"] == "High"])
low_vol_count = len(crypto_df[crypto_df["Volatility Level"] == "Low"])

st.write(f"High Volatility Coins: {high_vol_count}")
st.write(f"Low Volatility Coins: {low_vol_count}")

st.subheader("🧠 Market Insights")

if avg_change > 2:
    st.write("🟢 Market is bullish today with strong upward momentum.")
elif avg_change < -2:
    st.write("🔴 Market is bearish with downward pressure.")
else:
    st.write("🟡 Market is relatively stable.")
    
if best_coin["24h Change (%)"] > 1:
    st.success(f"🔥 {best_coin['Coin']} is showing strong upward momentum.")


# In[ ]:




