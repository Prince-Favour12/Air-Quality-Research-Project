import streamlit as st
import altair as alt
from streamlit_extras.colored_header import colored_header
from streamlit_extras.app_logo import add_logo
import pandas as pd
import numpy as np

df = pd.read_csv('data/City_Types.csv')
st.set_page_config(
    page_title="Air Quality Research Project",
    page_icon=":cloud:",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("Air Quality Project Insights")

st.write("""
## Overview
This project aims to analyze air quality data from various sources, including government agencies and research institutions. The goal is to understand the impact of air pollution on public health and the environment.
""")
st.dataframe(df.head())

st.divider()

city_co = df.groupby('City')['CO'].sum().sort_values().reset_index()

colored_header(
    label="Total CO Levels by City",
    description="This chart shows the total CO levels in each city, providing insights into air quality across different locations.",
    color_name="blue-30"
)

chart = alt.Chart(city_co).mark_bar().encode(
    x='City:N',
    y='CO:Q'
).properties(
    title='Total CO Levels by City',
    width=600,
    height=400
)

st.altair_chart(chart, use_container_width=True)
st.markdown("""
### **Observations:**
- The chart displays the total CO levels in each city, allowing for easy comparison.
- Cities with higher CO levels may indicate poorer air quality, which could have implications for public health and environmental policies.
""")

st.divider()

# Convert Date column to datetime
df['Date'] = pd.to_datetime(df['Date'])

# Extract month number
df['month'] = df['Date'].dt.month

# Get all float-type columns (assumed to be pollutants)
pollutants = df.select_dtypes(include=['Float64']).columns.tolist()

# Compute monthly averages
average_per_month = df.groupby('month')[pollutants].mean().reset_index()

# Map numeric month to name
month_order = ['January', 'February', 'March', 'April', 'May', 'June', 
               'July', 'August', 'September', 'October', 'November', 'December']
month_map = {i + 1: month for i, month in enumerate(month_order)}
average_per_month['month'] = average_per_month['month'].map(month_map)

# Melt the dataframe to long format for Altair
melted = average_per_month.melt(id_vars='month', var_name='Pollutant', value_name='Average Level')

# Show title and description
colored_header(
    label="Average Air Quality Metrics by Month",
    description="This chart shows the average air quality metrics for each month, helping to identify seasonal trends in air pollution.",
    color_name="blue-30"
)

# Plot multi-line chart
chart = alt.Chart(melted).mark_line(point=True).encode(
    x=alt.X('month:N', sort=month_order, title='Month'),
    y=alt.Y('Average Level:Q', title='Average Level'),
    color='Pollutant:N',
    tooltip=['month:N', 'Pollutant:N', 'Average Level:Q']
).properties(
    title='Average Air Quality Levels by Month',
    width=700,
    height=400
)

st.altair_chart(chart, use_container_width=True)

st.markdown("""
### **Observations:**
- The chart displays the average NO2 levels for each month, allowing for seasonal analysis.
- Higher NO2 levels in certain months may indicate increased vehicular traffic or industrial activity, which can be correlated with weather patterns and public health data.
""")

st.divider()

# Convert Date column to datetime
df['Date'] = pd.to_datetime(df['Date'])

# Extract hour (0–23)
df['hour'] = df['Date'].dt.hour

# Select only float columns (assumed to be air quality metrics)
pollutants = df.select_dtypes(include=['Float64']).columns.tolist()

# Calculate hourly averages
average_per_hour = df.groupby('hour')[pollutants].mean().reset_index()

# Melt the dataframe for Altair
melted = average_per_hour.melt(id_vars='hour', var_name='Pollutant', value_name='Average Level')

# Add visual header
colored_header(
    label="Average Air Quality Metrics by Hour of Day",
    description="This chart shows how air pollution levels fluctuate throughout the day across different pollutants.",
    color_name="violet-70"
)

# Plot the chart
chart = alt.Chart(melted).mark_line(point=True).encode(
    x=alt.X('hour:O', title='Hour of Day'),
    y=alt.Y('Average Level:Q', title='Average Level'),
    color='Pollutant:N',
    tooltip=['hour:O', 'Pollutant:N', 'Average Level:Q']
).properties(
    title='Hourly Average Air Quality Metrics',
    width=700,
    height=400
)

st.altair_chart(chart, use_container_width=True)
st.markdown("""### **Observations:**
- The chart displays the average air quality metrics for each hour of the day.
- Peaks in certain pollutants may indicate rush hour traffic or industrial activity, which can be correlated with public health data.
""")