import streamlit as st
import pandas as pd
import pickle

with open("best_model_rf_compressed.pkl.gz", "rb") as file:
    model = pickle.load(file)

with open("model_columns_compressed.pkl.gz", "rb") as file:
    model_columns = pickle.load(file)

st.set_page_config(page_title="BMW Car Sales Predictor", layout="wide")
st.title("🚗 BMW Car Sales Prediction")
st.write("Predict whether a BMW car model will have **High** or **Low** sales based on its features.")

col1, col2, col3 = st.columns(3)

with col1:
    model_input = st.selectbox("Select Car Model:", ["X1","X3","X5","i8","M3"])
    year_input = st.number_input("Enter Year:", min_value=1990, max_value=2025, value=2020)
    car_age = 2025 - year_input
    price_input = st.number_input("Enter Price (USD):", min_value=10000, max_value=200000, value=50000, step=1000)

with col2:
    fuel_input = st.selectbox("Fuel Type:", ["Petrol","Diesel","Electric","Hybrid"])
    trans_input = st.selectbox("Transmission:", ["Manual","Automatic"])
    color_input = st.selectbox("Color:", ["Red","Blue","Black","White","Other"])

with col3:
    region_input = st.selectbox("Region:", ["Europe","Asia","America","Other"])
    st.info(f"Car Age: {car_age} years")

user_dict = {
    "Year": year_input,
    "Price_USD": price_input,
    "Car_Age": car_age,
    "Model": model_input,
    "Fuel_Type": fuel_input,
    "Transmission": trans_input,
    "Color": color_input,
    "Region": region_input
}

user_df = pd.DataFrame([user_dict])
user_encoded = pd.get_dummies(user_df)

missing_cols = set(model_columns) - set(user_encoded.columns)
for c in missing_cols:
    user_encoded[c] = 0

user_encoded = user_encoded[model_columns]

if st.button("Predict Sales Classification"):
    prediction = model.predict(user_encoded)[0]
    probability = model.predict_proba(user_encoded)[0][1]
    st.markdown("---")
    if prediction == 1:
        st.success(f"✅ Prediction: High Sales (Probability: {probability:.2f})")
    else:
        st.warning(f"⚠️ Prediction: Low Sales (Probability: {1-probability:.2f})")