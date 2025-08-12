# 🌍 Air Quality Research Project

An interactive data science project to explore, visualize, and predict air pollution levels across various cities and sources using real-world datasets.

> 🧪 Built with Streamlit, Scikit-learn, Pandas, and Plotly.

---

## 📌 Overview

Air pollution is one of the biggest global challenges. This project combines open air quality datasets with machine learning to help:

- Understand **pollution trends** across cities, months, and seasons
- Visualize pollutant levels interactively (NO₂, CO, SO₂, PM10, PM2.5, O₃)
- Identify **major pollution sources** (Residential, Industry, Transport, etc.)
- Predict pollution categories and levels using trained ML models
- Educate users on how to reduce exposure and contribute to cleaner air

---

## 🗂️ Project Structure

├── app.py # Main Streamlit app launcher
├── pages/ # Multi-page Streamlit structure
│ ├── Visuals.py # Charts and pollutant breakdown
│ ├── Insights.py # Insights and seasonal patterns
│ ├── Prediction.py # Model prediction interface
│ ├── Education.py # Tips, articles, and advice
│ └── Feature_Importance.py # Feature impact on prediction
├── data/
│ └── City_Types.csv # Cleaned air quality dataset
├── pipeline.joblib # Trained ML model and encoders
├── requirements.txt
└── README.md


---

## 🌐 Data Sources

This project uses open-access, globally trusted sources:

- 🌱 [EPA – Environmental Protection Agency](https://www.epa.gov/)
- 🌍 [World Health Organization (WHO)](https://www.who.int/)
- 📊 [OpenAQ – Open Air Quality Data](https://openaq.org/)
- 📚 [Kaggle Datasets](https://www.kaggle.com/datasets)

---

## ⚙️ Features

- 📊 **Visual Dashboard**: Pollution by hour, month, season, and city
- 🔍 **Pollution Source Breakdown**: By type (Residential, Industrial, Transport, etc.)
- 🤖 **ML Prediction**: Predict pollution category or level
- 🧠 **Feature Importance Analysis**
- 📘 **Advice & Education**: Reduce risk and stay informed

---

## 🖼️ Screenshots

| Hourly View | Pollution Sources | Prediction |
|-------------|-------------------|-------------|
| *(Add Image)* | *(Add Image)* | *(Add Image)* |

You can add images using:
```markdown
![Screenshot](image/image.jpg)
```

## Technologies Used
- **Streamlit**: For building interactive web apps
- **Scikit-learn**: For machine learning models
- **Pandas**: For data manipulation
- **Plotly**: For interactive visualizations
- **Altair**: For declarative statistical visualizations
- **Joblib**: For model serialization
- **Streamlit Extras**: For enhanced UI components
- **Matplotlib**: For static visualizations
- **Seaborn**: For statistical data visualization