import streamlit as st
import pandas as pd
import joblib

# Load the trained model
model = joblib.load("house_rent_model.pkl")

st.title("California House Rent Prediction")
st.write("Enter the details of the house to predict its rent.")

# User Inputs
longitude = st.number_input("Longitude", value=-122.24)
latitude = st.number_input("Latitude", value=37.88)
housing_median_age = st.number_input("Housing Median Age", value=25.0)
total_rooms = st.number_input("Total Rooms", value=5000.0)
total_bedrooms = st.number_input("Total Bedrooms", value=1000.0)
population = st.number_input("Population", value=1000.0)
households = st.number_input("Households", value=400.0)
median_income = st.number_input("Median Income", value=3.0)

if st.button("Predict House Rent"):
    # Create a DataFrame for the input features
    input_data = pd.DataFrame([{
        "longitude": longitude,
        "latitude": latitude,
        "housing_median_age": housing_median_age,
        "total_rooms": total_rooms,
        "total_bedrooms": total_bedrooms,
        "population": population,
        "households": households,
        "median_income": median_income
    }])

    # Make prediction
    prediction = model.predict(input_data)[0]

    st.success(f"Estimated house rent: ${prediction:.2f}")
