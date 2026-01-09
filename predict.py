import joblib
import numpy as np

# Load the actual trained model
# Using a unique name like 'trained_model' prevents it from being overwritten
trained_model = joblib.load('saved/rf_Customer.pkl')

def predict_churn(input_features):
    # input_features is the 2D array sent from app.py
    prediction = trained_model.predict(input_features)
    return prediction