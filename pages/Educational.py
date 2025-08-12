import streamlit as st
import pandas as pd

# Educational Page
st.title("🧠 Learn How to Reduce Dangerous Pollutants")

# Optional intro
st.markdown("""
When a pollutant level is considered dangerous, it's important to understand its sources, effects, and how to mitigate it. Below are resources and tips to help reduce your exposure and emissions.
""")

# Dummy placeholder for pollutant passed from another page
selected_pollutant = st.session_state.get('selected_pollutant', 'NO2')  # default fallback

# Tips dictionary
reduction_tips = {
    'CO': "💡 Use catalytic converters in vehicles, ensure ventilation when using stoves or generators.",
    'NO': "🚗 Avoid congested traffic zones and reduce fossil fuel use.",
    'NO2': "🏠 Stay indoors during high NO2 hours; wear masks in polluted areas.",
    'SO2': "⚠️ Avoid industrial zones during peak times, use air purifiers indoors.",
    'PM2.5': "🧼 Use HEPA filters, avoid open burning, wear N95 masks outdoors.",
    'PM10': "🌬️ Wet down dust-prone areas, use sealed trash bins.",
    'O2': "✅ Generally safe — monitor only in high-altitude or medical environments.",
}

st.subheader(f"✅ Tips to Reduce `{selected_pollutant}`")

if selected_pollutant in reduction_tips:
    st.info(reduction_tips[selected_pollutant])
else:
    st.info("No tips available for this pollutant.")

# Optional: Articles or external links
st.markdown("### 📚 Useful Articles and Resources")
st.markdown("- [Air Quality & Your Health (WHO)](https://www.who.int/news-room/fact-sheets/detail/ambient-(outdoor)-air-quality-and-health)")
st.markdown("- [Understanding Air Pollution](https://www.epa.gov/air-quality-index)")
st.markdown("- [Reducing Particulate Matter Exposure](https://www.airnow.gov/)")

# Optional: Most contributing source
if 'Type' in st.session_state:
    top_type = st.session_state['Type']
    st.markdown(f"""
    ### 🔎 Main Source: **{top_type}**
    This category is the largest contributor to {selected_pollutant}. Consider community or policy-level changes to reduce emissions from this type.
    """)
