import streamlit as st
import numpy as np
import joblib

# Load trained model
model = joblib.load("house_price_model.joblib")

st.title("🏠 Bangalore House Price Predictor")

st.write("Enter house details to predict price")

# User Inputs
total_sqft = st.number_input("Total Square Feet", min_value=300.0, max_value=10000.0, step=50.0)

bath = st.number_input("Number of Bathrooms", min_value=1, max_value=10, step=1)

bhk = st.number_input("BHK", min_value=1, max_value=10, step=1)

price_per_sqft = st.number_input("Price per Sqft", min_value=1000.0, max_value=20000.0, step=100.0)

encoded_loc = st.number_input("Encoded Location Value", min_value=0, max_value=300, step=1)

# Predict button
if st.button("Predict Price"):
    input_data = np.array([[total_sqft, bath, bhk, price_per_sqft, encoded_loc]])
    
    prediction = model.predict(input_data)
    
    st.success(f"Estimated House Price: ₹ {round(prediction[0], 2)} Lakhs")