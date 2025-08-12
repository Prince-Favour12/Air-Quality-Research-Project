import streamlit as st
from streamlit_extras.colored_header import colored_header
from streamlit_extras.let_it_rain import rain

st.set_page_config(
    page_title="🌍 Air Quality Research Project",
    page_icon="🌫️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 🌧️ Optional: rain effect
rain(
    emoji="💨",
    font_size=25,
    falling_speed=5,
    animation_length="infinite",
)

st.title("🌍 Air Quality Research Project")
st.markdown("### Discover how data and machine learning are helping us breathe cleaner air.")

colored_header(
    label="📋 Project Overview",
    description="Understanding air pollution through data analytics, visual storytelling, and predictive modeling.",
    color_name="violet-70"
)

st.markdown("""
This interactive research project dives into air quality data from across the globe to uncover patterns, pollution sources, and their effects on our health and environment.

We use data science, machine learning, and rich visualizations to explore air pollution at a city, country, and global level.

---

""")

# 🌐 Data Sources
colored_header("🌐 Data Sources", "Where our air quality data comes from", "blue-70")
st.markdown("""
- 🌱 [U.S. Environmental Protection Agency (EPA)](https://www.epa.gov/)
- 🌍 [World Health Organization (WHO)](https://www.who.int/)
- 🧭 [OpenAQ](https://openaq.org/)
- 🧠 [Kaggle Datasets](https://www.kaggle.com/datasets)
""")

# 🔍 Methodology
colored_header("🔍 Methodology", "Step-by-step approach we followed", "green-70")
st.markdown("""
1. **📥 Data Collection** – Collect real-time and historical air quality data.
2. **🧹 Data Cleaning** – Remove inconsistencies and fill gaps.
3. **📊 Data Analysis** – Identify key pollutants, trends, and correlations.
4. **📈 Visualization** – Use charts to reveal hidden stories in the data.
5. **🤖 Prediction** – Train models to forecast future air quality levels.
""")

# 🧰 Tools
colored_header("🧰 Tools & Technologies", "Powering this project", "yellow-70")
st.markdown("""
- 🐍 Python
- 🧮 Pandas & NumPy
- 📊 Matplotlib & Seaborn
- 🤖 Scikit-learn
- 🎯 Streamlit for interactivity
""")

# 🚀 Getting Started
colored_header("🚀 Getting Started", "Run this project on your machine", "red-70")

st.code("""
# 1. Clone the repository
git clone https://github.com/Prince-Favour12/air-quality-research-project.git

# 2. Navigate into the project folder
cd air-quality-research-project

# 3. Install dependencies
pip install -r requirements.txt

# 4. Launch the Streamlit app
streamlit run app.py
""", language="bash")

st.markdown("Open your browser and go to **[http://localhost:8501](http://localhost:8501)** to interact with the app.")

st.divider()

st.subheader("Start exploring the project")
st.page_link('pages/insight.py', label='Go To Insights', icon="🔍")

st.success("🌟 Explore the pages on the sidebar to visualize, predict, and learn more about air pollution in your city!")