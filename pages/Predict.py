import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.inspection import permutation_importance

st.set_page_config(page_title="Pollution Type Prediction", layout="centered")
st.title("🏭 Pollution Source Type Prediction")
st.markdown("Predict the **pollution source category** (e.g., Residential, Industry) based on air quality levels.")

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv("data/City_Types.csv", parse_dates=["Date"])
    df["month"] = df["Date"].dt.month

    def get_season(month):
        if month in [12, 1, 2]: return "Winter"
        elif month in [3, 4, 5]: return "Spring"
        elif month in [6, 7, 8]: return "Summer"
        return "Autumn"

    df["Season"] = df["month"].apply(get_season)
    return df.dropna()

df = load_data()

# Encode categoricals
city_encoder = LabelEncoder()
season_encoder = LabelEncoder()
type_encoder = LabelEncoder()

df["City_enc"] = city_encoder.fit_transform(df["City"])
df["Season_enc"] = season_encoder.fit_transform(df["Season"])
df["Type_enc"] = type_encoder.fit_transform(df["Type"])

# Scale numeric
numeric_cols = ["month", "CO", "NO2", "O3", "PM10", "PM2.5", "SO2"]
scalers = {col: StandardScaler().fit(df[[col]]) for col in numeric_cols}
for col in numeric_cols:
    df[col + "_scaled"] = scalers[col].transform(df[[col]])

# Prepare data
features = ["City_enc", "Season_enc"] + [col + "_scaled" for col in numeric_cols]
target = "Type_enc"

X = df[features]
y = df[target]

# Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train classifier
model = LogisticRegression()
model.fit(X_train, y_train)

# User inputs
st.markdown("### ✍️ Enter air quality conditions:")
with st.form("input_form"):
    city = st.selectbox("City", city_encoder.classes_)
    season = st.selectbox("Season", season_encoder.classes_)
    month = st.slider("Month", 1, 12, 6)
    co = st.slider("CO", float(df["CO"].min()), float(df["CO"].max()), float(df["CO"].mean()))
    no2 = st.slider("NO2", float(df["NO2"].min()), float(df["NO2"].max()), float(df["NO2"].mean()))
    o3 = st.slider("O3", float(df["O3"].min()), float(df["O3"].max()), float(df["O3"].mean()))
    pm10 = st.slider("PM10", float(df["PM10"].min()), float(df["PM10"].max()), float(df["PM10"].mean()))
    pm2_5 = st.slider("PM2.5", float(df["PM2.5"].min()), float(df["PM2.5"].max()), float(df["PM2.5"].mean()))
    so2 = st.slider("SO2", float(df["SO2"].min()), float(df["SO2"].max()), float(df["SO2"].mean()))
    submitted = st.form_submit_button("🚀 Predict Pollution Source")

if submitted:
    try:
        city_val = city_encoder.transform([city])[0]
        season_val = season_encoder.transform([season])[0]
        scaled_inputs = {
            "month": scalers["month"].transform([[month]])[0][0],
            "CO": scalers["CO"].transform([[co]])[0][0],
            "NO2": scalers["NO2"].transform([[no2]])[0][0],
            "O3": scalers["O3"].transform([[o3]])[0][0],
            "PM10": scalers["PM10"].transform([[pm10]])[0][0],
            "PM2.5": scalers["PM2.5"].transform([[pm2_5]])[0][0],
            "SO2": scalers["SO2"].transform([[so2]])[0][0],
        }

        input_df = pd.DataFrame([[
            city_val,
            season_val,
            scaled_inputs["month"],
            scaled_inputs["CO"],
            scaled_inputs["NO2"],
            scaled_inputs["O3"],
            scaled_inputs["PM10"],
            scaled_inputs["PM2.5"],
            scaled_inputs["SO2"]
        ]], columns=features)

        # Predict
        pred_label = model.predict(input_df)[0]
        pred_class = type_encoder.inverse_transform([pred_label])[0]
        pred_proba = model.predict_proba(input_df)[0]

        st.success(f"🏷️ **Predicted Source Type**: `{pred_class}`")

        # Show prediction probabilities
        proba_df = pd.DataFrame({
            "Type": type_encoder.inverse_transform(np.arange(len(pred_proba))),
            "Probability": pred_proba
        }).sort_values(by="Probability", ascending=False)

        st.markdown("### 📊 Class Probabilities")
        st.bar_chart(proba_df.set_index("Type"))

        # Feature importance
        st.markdown("### 🔎 Feature Importances (Permutation)")
        perm = permutation_importance(model, X_test, y_test, n_repeats=10, random_state=42)
        importance_df = pd.DataFrame({
            "Feature": features,
            "Importance": perm.importances_mean
        }).sort_values(by="Importance", ascending=False)

        fig, ax = plt.subplots(figsize=(8, 5))
        ax.barh(importance_df["Feature"], importance_df["Importance"], color="orange")
        ax.set_title("Permutation Feature Importance")
        ax.invert_yaxis()
        st.pyplot(fig)

        # Advice
        st.markdown("### 💡 Advice Based on Source Type")
        advice = {
            "Residential": "🏠 Use cleaner cooking fuels, reduce generator use, and improve ventilation.",
            "Industry": "🏭 Enforce stricter emissions control, switch to cleaner technologies.",
            "Transportation": "🚗 Promote public transit and use of electric vehicles.",
            "Power": "🔌 Support renewable energy sources and cleaner grid power.",
        }
        st.info(advice.get(pred_class, "Be mindful of your environmental footprint!"))

    except Exception as e:
        st.error(f"❌ Prediction failed: {e}")
