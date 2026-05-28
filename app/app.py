import streamlit as st
import pandas as pd
import numpy as np
import joblib

# Load model and features
import os
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
model = joblib.load(os.path.join(BASE_DIR, 'models', 'grade_predictor_model.pkl'))
feature_names = joblib.load(os.path.join(BASE_DIR, 'models', 'feature_names.pkl'))

# Page config
st.set_page_config(page_title="Student Grade Predictor", page_icon="🎓", layout="centered")

# Title
st.title("🎓 Student Grade Predictor")
st.markdown("Predict a student's final grade based on their profile and previous grades.")
st.divider()

# Input section
st.subheader("Enter Student Details")

col1, col2, col3 = st.columns(3)

with col1:
    G1 = st.slider("Period 1 Grade (G1)", 0, 20, 10)
    G2 = st.slider("Period 2 Grade (G2)", 0, 20, 10)
    studytime = st.selectbox("Study Time", [1, 2, 3, 4], 
                  help="1=<2hrs, 2=2-5hrs, 3=5-10hrs, 4=>10hrs")

with col2:
    failures = st.selectbox("Past Failures", [0, 1, 2, 3])
    absences = st.slider("Number of Absences", 0, 75, 5)
    age = st.slider("Age", 15, 22, 17)

with col3:
    Medu = st.selectbox("Mother's Education", [0, 1, 2, 3, 4],
              help="0=none, 1=primary, 2=middle, 3=secondary, 4=higher")
    Fedu = st.selectbox("Father's Education", [0, 1, 2, 3, 4])
    health = st.selectbox("Health Status", [1, 2, 3, 4, 5],
                help="1=very bad, 5=very good")

st.divider()

# Predict button
if st.button("🔮 Predict Final Grade", use_container_width=True):
    
    # Build input dataframe with all zeros
    input_data = pd.DataFrame(0, index=[0], columns=feature_names)
    
    # Fill in the values we have
    for col in ['G1', 'G2', 'age', 'studytime', 'failures', 
                'absences', 'Medu', 'Fedu', 'health']:
        if col in input_data.columns:
            input_data[col] = eval(col)
    
    # Make prediction
    prediction = model.predict(input_data)[0]
    prediction = round(max(0, min(20, prediction)), 1)
    
    # Display result
    st.divider()
    st.subheader("Prediction Result")
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Predicted Final Grade", f"{prediction} / 20")
    with col2:
        if prediction >= 14:
            st.success("Excellent performance expected! 🌟")
        elif prediction >= 10:
            st.info("Good performance expected! 👍")
        else:
            st.warning("Student may need extra support ⚠️")