import streamlit as st
import numpy as np
import pandas as pd
from predict import predict_churn

st.title("Customer Churn Prediction App")
st.write("Enter customer details below to predict whether the customer will churn or not.")

# --- Input Fields ---
gender = st.selectbox('Gender', ['Male', 'Female'])
SeniorCitizen = st.selectbox('Senior Citizen', [0, 1])
Partner = st.selectbox('Partner', ['Yes', 'No'])
Dependents = st.selectbox('Dependents', ['Yes', 'No'])
tenure = st.number_input('Tenure (months)', min_value=0, max_value=100, value=12)

PhoneService = st.selectbox('Phone Service', ['Yes', 'No'])
MultipleLines = st.selectbox('Multiple Lines', ['Yes', 'No', 'No phone service'])
InternetService = st.selectbox('Internet Service', ['DSL', 'Fiber optic', 'No'])
OnlineSecurity = st.selectbox('Online Security', ['Yes', 'No', 'No internet service'])
OnlineBackup = st.selectbox('Online Backup', ['Yes', 'No', 'No internet service'])
DeviceProtection = st.selectbox('Device Protection', ['Yes', 'No', 'No internet service'])
TechSupport = st.selectbox('Tech Support', ['Yes', 'No', 'No internet service'])
StreamingTV = st.selectbox('Streaming TV', ['Yes', 'No', 'No internet service'])
StreamingMovies = st.selectbox('Streaming Movies', ['Yes', 'No', 'No internet service'])
Contract = st.selectbox('Contract Type', ['Month-to-month', 'One year', 'Two year'])
PaperlessBilling = st.selectbox('Paperless Billing', ['Yes', 'No'])
PaymentMethod = st.selectbox('Payment Method', [
    'Electronic check', 'Mailed check', 'Bank transfer (automatic)', 'Credit card (automatic)'
])
MonthlyCharges = st.number_input('Monthly Charges', min_value=0.0, max_value=200.0, value=70.0)
TotalCharges = st.number_input('Total Charges', min_value=0.0, max_value=10000.0, value=1000.0)

# --- Prediction Section ---
if st.button("Predict Churn"):
    # 1. Manual mapping (Note the COMMAS at the end of each line)
    data = [
        1 if gender == 'Female' else 0,
        SeniorCitizen,
        1 if Partner == 'Yes' else 0,
        1 if Dependents == 'Yes' else 0,
        tenure,
        1 if PhoneService == 'Yes' else 0,
        2 if MultipleLines == 'Yes' else (0 if MultipleLines == 'No' else 1),
        1 if InternetService == 'Fiber optic' else (0 if InternetService == 'DSL' else 2),
        1 if OnlineSecurity == 'Yes' else (0 if OnlineSecurity == 'No' else 2),
        1 if OnlineBackup == 'Yes' else (0 if OnlineBackup == 'No' else 2),
        1 if DeviceProtection == 'Yes' else (0 if DeviceProtection == 'No' else 2),
        1 if TechSupport == 'Yes' else (0 if TechSupport == 'No' else 2),
        1 if StreamingTV == 'Yes' else (0 if StreamingTV == 'No' else 2),
        1 if StreamingMovies == 'Yes' else (0 if StreamingMovies == 'No' else 2),
        0 if Contract == 'Month-to-month' else (1 if Contract == 'One year' else 2),
        1 if PaperlessBilling == 'Yes' else 0,
        {'Electronic check': 2, 'Mailed check': 3, 'Bank transfer (automatic)': 0, 'Credit card (automatic)': 1}[PaymentMethod],
        MonthlyCharges,
        TotalCharges
    ]

    # 2. Reshape for the model
    input_data = np.array([data])

    # 3. Call prediction
    prediction = predict_churn(input_data)

    # 4. Display result
    st.divider()
    if prediction[0] == 1:
        st.error("Result: The customer is likely to **CHURN**.")
    else:
        st.success("Result: The customer is likely to **STAY**.")