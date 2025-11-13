import streamlit as st
import joblib
import pandas as pd

# Load model
model = joblib.load("yield_prediction_model.pkl")

# App title
st.title("🌾 Wheat Yield Prediction App")

# User inputs
soil_type = st.selectbox("Soil Type:", ["Sandyloam", "Clay", "Loam", "Silt"])
ph = st.slider("Soil pH:", 4.0, 9.0, 6.5, 0.1)
nitrogen = st.slider("Nitrogen (kg/ha):", 0, 300, 120, 10)

# Predict button
if st.button("Predict Yield"):
    input_data = pd.DataFrame([[soil_type, ph, nitrogen]], columns=["Soil_type", "pH", "Nitrogen"])
    predicted_yield = model.predict(input_data)[0]
    st.success(f"Predicted Yield: {predicted_yield:,.0f} kg/ha")
