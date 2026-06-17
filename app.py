import streamlit as st
import numpy as np
import joblib


# Load trained model
model = joblib.load("house_price_model.pkl")


# App title
st.title("🏠 House Price Prediction App")

st.write(
    "Enter house details to predict the price"
)


# Inputs

area = st.number_input(
    "Area (Square Feet)",
    min_value=300
)


bedrooms = st.number_input(
    "Bedrooms",
    min_value=1
)


bathrooms = st.number_input(
    "Bathrooms",
    min_value=1
)


age = st.number_input(
    "Age of Property",
    min_value=0
)


parking = st.number_input(
    "Parking Slots",
    min_value=0
)


# Prediction

if st.button("Predict Price"):

    input_data = np.array(
        [[
            area,
            bedrooms,
            bathrooms,
            age,
            parking
        ]]
    )


    prediction = model.predict(
        input_data
    )


    price = prediction[0]


    st.success(
        f"Estimated Price: ₹ {price:,.0f}"
    )
    