
import streamlit as st
import pandas as pd
import joblib

# Load trained model
rf_user_model = joblib.load("pcos_model.pkl")
user_features = joblib.load("pcos_features.pkl")

st.set_page_config(
    page_title="PCOS-AI",
    page_icon="🩺",
    layout="centered"
)

st.title("🩺 PCOS-AI")
st.subheader("Explainable AI & Expert System")
st.write("PCOS Risk Assessment System")

st.divider()

st.info("Enter your information for PCOS risk assessment.")

st.header("Symptoms")

cycle = st.selectbox(
    "Is your menstrual cycle irregular?",
    ["No", "Yes"]
)

weight = st.selectbox(
    "Have you experienced weight gain?",
    ["No", "Yes"]
)

skin = st.selectbox(
    "Do you have skin darkening?",
    ["No", "Yes"]
)

hair = st.selectbox(
    "Do you have excess hair growth?",
    ["No", "Yes"]
)

pimples = st.selectbox(
    "Do you have pimples?",
    ["No", "Yes"]
)

fast_food = st.selectbox(
    "Do you frequently eat fast food?",
    ["No", "Yes"]
)

bmi = st.number_input(
    "Enter BMI",
    min_value=10.0,
    max_value=60.0,
    value=22.0
)

st.header("Ultrasound Information")

right = st.number_input(
    "Right follicle count",
    min_value=0,
    value=0
)

left = st.number_input(
    "Left follicle count",
    min_value=0,
    value=0
)

if st.button("Assess PCOS Risk"):

    user_data = pd.DataFrame([[
        4 if cycle == "Yes" else 2,
        1 if weight == "Yes" else 0,
        1 if skin == "Yes" else 0,
        1 if hair == "Yes" else 0,
        1 if pimples == "Yes" else 0,
        1 if fast_food == "Yes" else 0,
        bmi,
        right,
        left
    ]], columns=user_features)

    prediction = rf_user_model.predict(user_data)

    factors = []

    if cycle == "Yes":
        factors.append("Irregular menstrual cycle")
    if weight == "Yes":
        factors.append("Weight gain")
    if skin == "Yes":
        factors.append("Skin darkening")
    if hair == "Yes":
        factors.append("Excess hair growth")
    if pimples == "Yes":
        factors.append("Pimples")
    if fast_food == "Yes":
        factors.append("Frequent fast food")
    if bmi >= 25:
        factors.append("Higher BMI")
    if right >= 10:
        factors.append("Higher right follicle count")
    if left >= 10:
        factors.append("Higher left follicle count")

    score = len(factors)

    if score >= 5:
        risk = "High Risk"
    elif score >= 3:
        risk = "Moderate Risk"
    else:
        risk = "Low Risk"

    st.divider()
    st.header("Assessment Results")

    if prediction[0] == 1:
        st.warning("Higher PCOS Risk Pattern Detected")
    else:
        st.success("Lower PCOS Risk Pattern Detected")

    st.subheader("Expert System Result")
    st.metric("Rule-Based Risk Level", risk)

    st.write("Detected Factors:")

    for factor in factors:
        st.write("•", factor)

    st.caption(
        "This is a risk assessment tool, not a medical diagnosis."
    )
