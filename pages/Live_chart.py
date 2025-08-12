import pandas as pd
import altair as alt
import streamlit as st
import plotly.express as px
from streamlit_extras.colored_header import colored_header

st.set_page_config(
    page_title="Air Quality Research Project",
    page_icon=":cloud:",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("Air Quality Project Charts")

df = pd.read_csv('data/City_Types.csv')
st.dataframe(df.head())

st.divider()


# Parse datetime and create time features
df['Date'] = pd.to_datetime(df['Date'])
df['hour'] = df['Date'].dt.hour
df['month'] = df['Date'].dt.month

# Define season function
def get_season(month):
    if month in [12, 1, 2]:
        return 'Winter'
    elif month in [3, 4, 5]:
        return 'Spring'
    elif month in [6, 7, 8]:
        return 'Summer'
    else:
        return 'Autumn'

df['Season'] = df['month'].apply(get_season)

# Month names for ordered display
month_order = ['January', 'February', 'March', 'April', 'May', 'June',
               'July', 'August', 'September', 'October', 'November', 'December']
df['month_name'] = df['month'].map(lambda x: month_order[x - 1])

# ---------------- UI ----------------
st.sidebar.title("Filter Options")

city_list = df['City'].unique().tolist()
selected_city = st.sidebar.selectbox("Select City", options=city_list)

# Filter by selected city
df_city = df[df['City'] == selected_city]

# Pollutants (float columns)
pollutants = df_city.select_dtypes(include=['Float64']).columns.tolist()
selected_pollutant = st.sidebar.selectbox("Select Pollutant", options=pollutants)

# Grouping preference
time_group = st.sidebar.radio("Group Data By", options=["Hour", "Month"])

# Header section
colored_header(
    label=f"{selected_pollutant} in {selected_city} by Season and {time_group}",
    description="Visual comparison of air quality changes by season over time.",
    color_name="violet-70"
)

# ---------------- Plotting ----------------

if time_group == "Hour":
    # Group by Season and Hour for Line Chart
    grouped = df_city.groupby(['Season', 'hour'])[selected_pollutant].mean().reset_index()

    fig = px.line(
        grouped,
        x='hour',
        y=selected_pollutant,
        color='Season',
        markers=True,
        title=f'Hourly Average {selected_pollutant} by Season in {selected_city}',
        labels={'hour': 'Hour of Day', selected_pollutant: 'Average Level'},
        color_discrete_map={
            'Winter': '#1f77b4',
            'Spring': '#2ca02c',
            'Summer': '#ff7f0e',
            'Autumn': '#d62728'
        }
    )

else:
    # Group by Season and Month for Bar Chart
    grouped = df_city.groupby(['Season', 'month_name'])[selected_pollutant].mean().reset_index()

    # Ensure correct month order
    grouped['month_name'] = pd.Categorical(grouped['month_name'], categories=month_order, ordered=True)
    grouped = grouped.sort_values('month_name')

    fig = px.bar(
        grouped,
        x='month_name',
        y=selected_pollutant,
        color='Season',
        barmode='group',
        title=f'Monthly Average {selected_pollutant} by Season in {selected_city}',
        labels={'month_name': 'Month', selected_pollutant: 'Average Level'},
        color_discrete_map={
            'Winter': '#1f77b4',
            'Spring': '#2ca02c',
            'Summer': '#ff7f0e',
            'Autumn': '#d62728'
        }
    )

# Shared layout tweaks
fig.update_layout(
    template='plotly_dark',
    title_x=0.5,
    plot_bgcolor='rgba(0,0,0,0)',
    paper_bgcolor='rgba(0,0,0,0)',
    font=dict(color='white'),
    legend_title_text='Season'
)

# Show the final chart
st.plotly_chart(fig, use_container_width=True)

# --- Advisory Note Section ---

# Get overall average per pollutant in the selected city
avg_by_pollutant = df_city[pollutants].mean()

# Get the most dangerous (highest average) pollutant
most_dangerous = avg_by_pollutant.idxmax()
highest_value = avg_by_pollutant.max()

# Get current selected pollutant average
current_avg = avg_by_pollutant[selected_pollutant]

# Define pollutant advisory dictionary
pollutant_advice = {
    'CO': {
        'risk': 'Carbon monoxide (CO) reduces oxygen delivery to the body’s organs and tissues.',
        'advice': 'Avoid idling cars indoors and ensure good ventilation when using generators or stoves.'
    },
    'NO': {
        'risk': 'Nitric oxide (NO) can irritate the lungs and lower resistance to respiratory infections.',
        'advice': 'Reduce exposure by avoiding traffic-heavy areas during rush hours.'
    },
    'NO2': {
        'risk': 'Nitrogen dioxide (NO₂) causes inflammation of the airways and worsens asthma symptoms.',
        'advice': 'Stay indoors during high NO₂ periods, especially if you have respiratory conditions.'
    },
    'SO2': {
        'risk': 'Sulfur dioxide (SO₂) affects the respiratory system and the lungs.',
        'advice': 'Limit outdoor activity when levels are high, especially near industrial zones.'
    },
    'PM2.5': {
        'risk': 'Fine particulate matter (PM2.5) penetrates deep into the lungs and bloodstream.',
        'advice': 'Use air purifiers indoors and avoid outdoor exercise during pollution spikes.'
    },
    'PM10': {
        'risk': 'Coarse particulate matter (PM10) can cause respiratory irritation and aggravate asthma.',
        'advice': 'Close windows and use protective masks in dusty environments.'
    },
    'O2': {
        'risk': 'Oxygen (O₂) is essential and not harmful unless extremely low or high in pressure.',
        'advice': 'Monitor levels in medical or high-altitude conditions, but usually safe in ambient air.'
    }
}

# Get risk info for selected pollutant
if selected_pollutant in pollutant_advice:
    risk_info = pollutant_advice[selected_pollutant]['risk']
    advice_info = pollutant_advice[selected_pollutant]['advice']
else:
    risk_info = "No specific health note found."
    advice_info = ""

# Display the note
st.markdown("---")
st.subheader("🔍 Health Advisory & Notes")
st.markdown(f"""
**Selected Pollutant:** `{selected_pollutant}`  
**Average Level in {selected_city}:** `{current_avg:.2f}`  
**Most Prevalent Pollutant:** `{most_dangerous}` ({highest_value:.2f})

**⚠️ Risk:** {risk_info}  
**✅ Advice:** {advice_info}
""")



# --- After Advisory Section ---
if selected_pollutant == most_dangerous:
    st.warning(f"⚠️ {selected_pollutant} has the **highest average concentration** in {selected_city}. Consider taking extra precautions.")

    # Get top contributing Type for this pollutant
    if 'Type' in df_city.columns:
        type_contrib = (
            df_city.groupby('Type')[selected_pollutant]
            .mean()
            .sort_values(ascending=False)
        )
        top_type = type_contrib.idxmax()
        top_value = type_contrib.max()

        st.markdown(f"**Top Contributor:** `{top_type}` → Avg Level: `{top_value:.2f}`")
        st.markdown("🔗 [Learn how to reduce this pollutant →](./Educational)")
