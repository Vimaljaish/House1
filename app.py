import streamlit as st
import pandas as pd
import pickle

# Load trained model
with open("linear_regression_model.pkl", "rb") as f:
    model = pickle.load(f)

# Load feature names
with open("columns.pkl", "rb") as f:
    columns = pickle.load(f)

st.set_page_config(page_title="House Price Prediction", page_icon="🏠")

st.title("🏠 House Price Prediction")
st.write("Enter the house details below.")

# Numerical inputs
longitude = st.number_input("Longitude", value=-122.23, format="%.5f")
latitude = st.number_input("Latitude", value=37.88, format="%.5f")
housing_median_age = st.number_input("Housing Median Age", min_value=1, value=20)
total_rooms = st.number_input("Total Rooms", min_value=1, value=2000)
total_bedrooms = st.number_input("Total Bedrooms", min_value=1, value=400)
population = st.number_input("Population", min_value=1, value=1000)
households = st.number_input("Households", min_value=1, value=350)
median_income = st.number_input("Median Income", min_value=0.0, value=5.0)

# Categorical input
ocean = st.selectbox(
    "Ocean Proximity",
    ["<1H OCEAN", "INLAND", "ISLAND", "NEAR BAY", "NEAR OCEAN"]
)

if st.button("Predict Price"):

    # Create input dictionary
    input_data = {
        "longitude": longitude,
        "latitude": latitude,
        "housing_median_age": housing_median_age,
        "total_rooms": total_rooms,
        "total_bedrooms": total_bedrooms,
        "population": population,
        "households": households,
        "median_income": median_income,
    }

    # Add all training columns with default value 0
    for col in columns:
        if col.startswith("ocean_proximity_"):
            input_data[col] = 0

    # Set selected category
    dummy_col = f"ocean_proximity_{ocean}"
    if dummy_col in input_data:
        input_data[dummy_col] = 1

    # Convert to DataFrame
    input_df = pd.DataFrame([input_data])

    # Ensure exact column order
    input_df = input_df.reindex(columns=columns, fill_value=0)

    # Prediction
    prediction = model.predict(input_df)[0]

    st.success(f"🏡 Predicted House Price: ${prediction:,.2f}")