import streamlit as st
import pandas as pd
import joblib

# Load artifacts
try:
    model = joblib.load("../data/model.joblib")
    zip_map = joblib.load("../data/zip_map.joblib")
except FileNotFoundError:
    st.error("Model files not found. Check your 'data' folder.")
    st.stop()

st.title("🏡 House Price Predictor")

# Inputs
col1, col2 = st.columns(2)
with col1:
    bed = st.number_input("Bedrooms", 1, 20, 3)
    bath = st.number_input("Bathrooms", 1, 20, 2)
with col2:
    size = st.number_input("Size (sq ft)", 100, 50000, 2000)
    zip_code = st.number_input("Zip Code", 1000, 99999, 90210)

if st.button("Predict Price"):
    avg_price = zip_map.get(zip_code, 500000)
    input_data = pd.DataFrame({
        'bed': [bed], 'bath': [bath], 'acre_lot': [0.5],
        'house_size': [size], 'sold_year': [2024], 'sold_month': [6],
        'zip_code_count': [500], 'zip_code_mean': [avg_price]
    })
    prediction = model.predict(input_data)[0]
    st.success(f"💰 Estimated Price: ${prediction:,.2f}")