
import streamlit as st
import pandas as pd
import numpy as np
import joblib

from datetime import date

# --------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Bike Rental Prediction",
    page_icon="🚲",
    layout="wide"
)

# --------------------------------
# 2. LOAD TRAINED MODEL
# --------------------------------

@st.cache_resource
def load_model():
    return joblib.load("final_bike_rental_model.pkl")

model = load_model()

# --------------------------------
# 3. APPLICATION TITLE
# --------------------------------

st.title("🚲 Bike Rental Prediction")
st.subheader("Daily Bike Rental Demand Forecasting")

st.write(
    "Enter date and weather information "
    "to estimate the number of daily bike rentals."
)

st.info(
    "This model was trained on historical data from 2011–2012. "
    "Select a date within this period for a historically "
    "supported demonstration."
)

# --------------------------------
# 4. DATE INPUT
# --------------------------------

st.header("📅 Date Information")

selected_date = st.date_input(
    "Select Prediction Date",
    value=date(2012, 7, 1),
    min_value=date(2011, 1, 1),
    max_value=date(2012, 12, 31)
)

# Automatically calculate date features

month = selected_date.month

year = selected_date.year

# Dataset encoding: 2011 = 0, 2012 = 1
yr = year - 2011

# Dataset weekday encoding: Sunday = 0
weekday = (selected_date.weekday() + 1) % 7

# Dataset season encoding
season = (month - 1) // 3 + 1

# Cyclical date features
day_of_year = selected_date.timetuple().tm_yday

day_sin = np.sin(
    2 * np.pi * day_of_year / 365.25
)

day_cos = np.cos(
    2 * np.pi * day_of_year / 365.25
)

# --------------------------------
# 5. CALENDAR INFORMATION
# --------------------------------

st.header("📆 Calendar Information")

holiday = st.checkbox("Is this date a holiday?")

workingday = int(
    weekday not in [0, 6] and not holiday
)

st.write("Season:", season)
st.write("Month:", month)
st.write("Weekday:", weekday)
st.write("Working Day:", workingday)

# --------------------------------
# 6. WEATHER INFORMATION
# --------------------------------

st.header("🌤️ Weather Information")

col1, col2 = st.columns(2)

with col1:

    temp = st.slider(
        "Temperature (normalized)",
        min_value=0.059,
        max_value=0.862,
        value=0.495,
        step=0.001
    )

    atemp = st.slider(
        "Feeling Temperature (normalized)",
        min_value=0.079,
        max_value=0.841,
        value=0.474,
        step=0.001
    )

with col2:

    hum = st.slider(
        "Humidity (normalized)",
        min_value=0.0,
        max_value=0.973,
        value=0.628,
        step=0.001
    )

    windspeed = st.slider(
        "Wind Speed (normalized)",
        min_value=0.022,
        max_value=0.507,
        value=0.190,
        step=0.001
    )

weathersit = st.selectbox(
    "Weather Situation",
    options=[1, 2, 3],
    format_func=lambda x: {
        1: "Clear / Few Clouds",
        2: "Mist / Cloudy",
        3: "Light Rain / Snow"
    }[x]
)

# --------------------------------
# 7. PREDICTION
# --------------------------------

st.header("📊 Bike Rental Prediction")

if st.button("Predict Bike Rentals", type="primary"):

    input_data = pd.DataFrame({

        'season': [season],
        'yr': [yr],
        'mnth': [month],
        'holiday': [int(holiday)],
        'weekday': [weekday],
        'workingday': [workingday],
        'weathersit': [weathersit],
        'temp': [temp],
        'atemp': [atemp],
        'hum': [hum],
        'windspeed': [windspeed],
        'day_sin': [day_sin],
        'day_cos': [day_cos]

    })

    # Generate prediction

    prediction = model.predict(input_data)[0]

    prediction = max(0, round(prediction))

    st.success("Prediction Completed!")

    st.metric(
        label="Predicted Daily Bike Rentals",
        value=f"{prediction:,} bikes"
    )

    st.write(
        f"Estimated bike rentals for "
        f"{selected_date.strftime('%d %B %Y')}."
    )

    with st.expander("View Model Input Data"):
        st.dataframe(input_data, width="stretch")
