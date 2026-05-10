# Save this as app.py

import streamlit as st
import joblib

model = joblib.load("model.pkl")

st.title("SuperKart Sales Prediction")

inputs = []

feature_names = [
    "Product Weight",
    "Sugar Content",
    "Allocated Area",
    "MRP",
    "Store Age",
    "Store Size",
    "City Type",
    "Store Type",
    "Product Type",
    "Store Establishment Year"
]

inputs = []

for feature in feature_names:
    val = st.number_input(feature)
    inputs.append(val)

if st.button("Predict"):
    pred = model.predict([inputs])
    st.success(f"Prediction: {pred[0]}")