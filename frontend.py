import streamlit as st
import numpy as np
import pickle

# Load trained model
# model = pickle.load(open("model.pkl", "rb"))

st.title("Cancer Prediction App")
st.write("Enter cell features to predict likelihood of cancer")

# Example input fields (adjust based on your dataset)
radius_mean = st.number_input("Radius Mean", min_value=0.0)
texture_mean = st.number_input("Texture Mean", min_value=0.0)
perimeter_mean = st.number_input("Perimeter Mean", min_value=0.0)
area_mean = st.number_input("Area Mean", min_value=0.0)
smoothness_mean = st.number_input("Smoothness Mean", min_value=0.0)

# Predict button
if st.button("Predict"):
    features = np.array([[radius_mean, texture_mean, perimeter_mean, area_mean, smoothness_mean]])
    
    prediction = 1 # model.predict(features)[0]
    #probability = model.predict_proba(features)[0][1]

    if prediction == 1:
        st.error(f"⚠️ High likelihood of cancer (Probability: {probability:.2f})")
    else:
        st.success(f"✅ Low likelihood of cancer (Probability: {probability:.2f})")

    st.warning("This is not a medical diagnosis. Please consult a doctor.")