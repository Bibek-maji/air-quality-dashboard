import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

df=pd.read_csv("clean_city_day.csv")

st.set_page_config(page_title="Air Quality in India", page_icon="🌫️", layout="wide") #uses the full page width
st.title("🌫️ Air Quality in Indian Cities") #shows the heading
st.write("Compare pollution levels across cities and months.")

plt.style.use("seaborn-v0_8-whitegrid") #cleaner chart background

#Creates a dropdown. "Select year" is its label, unique() gets each year once, and sorted(..., reverse=True) puts the newest first. Your choice is stored in year.
year = st.selectbox("Select year", sorted(df["Year"].unique(), reverse=True))

#Keeps only the rows for that year.
data = df[df["Year"] == year]

# Splits the page into two side-by-side columns.
col1, col2 = st.columns(2)

# Shows a label with a big number in the left column. round(..., 1) keeps one decimal place.
col1.metric("Average AQI", round(data["AQI"].mean(), 1), border=True)
# Shows the number of different cities in the right column.
col2.metric("Cities", data["City"].nunique(), border=True)

st.divider() #line between the numbers and the charts

# first row of charts
left, right = st.columns(2)

# top 10 cities
with left:
    st.subheader("Most Polluted Cities")
    top = data.groupby("City")["AQI"].mean().sort_values(ascending=False).head(10)
    fig, ax = plt.subplots()
    top.plot(kind="bar", ax=ax, color="indianred")
    ax.set_ylabel("Average AQI")
    st.pyplot(fig)

# monthly trend
with right:
    st.subheader("AQI by Month")
    monthly = data.groupby("Month")["AQI"].mean()
    fig, ax = plt.subplots()
    monthly.plot(kind="line", marker="o", ax=ax, color="darkorange", linewidth=2)
    ax.set_ylabel("Average AQI")
    st.pyplot(fig)

# second row of charts
left, right = st.columns(2)

# 10 cleanest cities
with left:
    st.subheader("Cleanest Cities")
    clean = data.groupby("City")["AQI"].mean().sort_values().head(10)
    fig, ax = plt.subplots()
    clean.plot(kind="bar", ax=ax, color="seagreen")
    ax.set_ylabel("Average AQI")
    st.pyplot(fig)

# PM2.5 and PM10 in the most polluted cities
with right:
    st.subheader("PM2.5 and PM10 in Top Cities")
    pm = data.groupby("City")[["PM2.5", "PM10"]].mean().loc[top.index]
    fig, ax = plt.subplots()
    pm.plot(kind="bar", ax=ax, color=["steelblue", "lightsteelblue"])
    ax.set_ylabel("Average level (µg/m³)")
    st.pyplot(fig)