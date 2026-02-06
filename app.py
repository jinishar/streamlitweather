import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from vega_datasets import data

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Seattle Weather Explorer",
    page_icon="🌧️",
    layout="wide"
)

# CUSTOM COLORS
st.markdown("""
<style>
h1 {color:#1f4e79;}
h2 {color:#2e86c1;}
</style>
""", unsafe_allow_html=True)

# TITLE
st.title("🌧️ Seattle Weather Explorer")
st.write("Customized Streamlit application using Vega Seattle Weather dataset")

# LOAD DATASETS
weather_df = data.seattle_weather()
weather_df["date"] = pd.to_datetime(weather_df["date"])

# LOCAL AIR QUALITY FILE
air_df = pd.read_csv("air_quality.csv")

# SIDEBAR FILTERS
st.sidebar.header("Filters")

start_date = st.sidebar.date_input(
    "Start Date", weather_df["date"].min()
)

end_date = st.sidebar.date_input(
    "End Date", weather_df["date"].max()
)

weather_type = st.sidebar.selectbox(
    "Weather Type",
    weather_df["weather"].unique()
)

min_temp = st.sidebar.slider(
    "Minimum Max Temperature (°C)",
    int(weather_df["temp_max"].min()),
    int(weather_df["temp_max"].max()),
    0
)

# FILTER DATA
filtered = weather_df[
    (weather_df["date"] >= pd.to_datetime(start_date)) &
    (weather_df["date"] <= pd.to_datetime(end_date)) &
    (weather_df["weather"] == weather_type) &
    (weather_df["temp_max"] >= min_temp)
]

# SUMMARY
st.subheader("📊 Summary Statistics")

c1, c2, c3 = st.columns(3)
c1.metric("Avg Max Temp", f"{filtered['temp_max'].mean():.1f} °C")
c2.metric("Avg Min Temp", f"{filtered['temp_min'].mean():.1f} °C")
c3.metric("Records", len(filtered))

# TEMPERATURE TREND
st.subheader("🌡️ Temperature Trend")

fig1, ax1 = plt.subplots()
ax1.plot(filtered["date"], filtered["temp_max"], label="Max Temp")
ax1.plot(filtered["date"], filtered["temp_min"], label="Min Temp")
ax1.set_xlabel("Date")
ax1.set_ylabel("Temperature (°C)")
ax1.legend()
plt.xticks(rotation=45)
st.pyplot(fig1)

st.subheader("🌧️ Precipitation Trend")

fig2, ax2 = plt.subplots()
ax2.plot(filtered["date"], filtered["precipitation"], color="green")
ax2.set_xlabel("Date")
ax2.set_ylabel("Precipitation")
plt.xticks(rotation=45)
st.pyplot(fig2)


# AIR QUALITY TREND
st.subheader("🌫️ Air Quality (PM2.5)")

fig3, ax3 = plt.subplots()
ax3.plot(air_df["year"], air_df["pm25"], marker="o", color="red")
ax3.set_xlabel("Year")
ax3.set_ylabel("PM2.5 Level")
st.pyplot(fig3)

# TABLE
st.subheader("📋 Filtered Weather Data")
st.dataframe(filtered)

