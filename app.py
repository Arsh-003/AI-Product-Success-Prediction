import streamlit as st
import pickle
import numpy as np

# Load model and scaler
model = pickle.load(open("model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))

st.title("AI Product Success Prediction System")

st.write("Enter Product Details")

# Numerical Inputs
price = st.number_input("Price", min_value=0)
marketing_budget = st.number_input("Marketing Budget", min_value=0)
customer_rating = st.number_input("Customer Rating", min_value=0.0, max_value=5.0)
competitors = st.number_input("Competitors", min_value=0)

# Dropdowns
season = st.selectbox(
    "Season",
    ["Spring", "Summer", "Autumn", "Winter"]
)

category = st.selectbox(
    "Category",
    ["Electronics", "Fashion", "Home"]
)

brand_popularity = st.number_input("Brand Popularity", min_value=0)
social_media_score = st.number_input("Social Media Score", min_value=0)
launch_month = st.number_input("Launch Month", min_value=1, max_value=12)
customer_reviews = st.number_input("Customer Reviews", min_value=0)
discount_percentage = st.number_input("Discount Percentage", min_value=0)

# Manual Encoding (must match training)
season_map = {
    "Autumn": 0,
    "Spring": 1,
    "Summer": 2,
    "Winter": 3
}

category_map = {
    "Electronics": 0,
    "Fashion": 1,
    "Home": 2
}

season = season_map[season]
category = category_map[category]

if st.button("Predict"):

    data = np.array([[price,
                      marketing_budget,
                      customer_rating,
                      competitors,
                      season,
                      category,
                      brand_popularity,
                      social_media_score,
                      launch_month,
                      customer_reviews,
                      discount_percentage]])

    data = scaler.transform(data)

    prediction = model.predict(data)

    if prediction[0] == 1:
        st.success("✅ Product Will Be Successful")
    else:
        st.error("❌ Product May Fail")