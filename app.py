# -*- coding: utf-8 -*-
"""
Created on Fri Nov  7 02:26:27 2025

@author: USER
"""

import pickle
import pandas as pd
import streamlit as st

# Load the trained model
loaded_model = pickle.load(open(
    'C:/Users/USER/OneDrive/Machine learning summative assessment og/crops_yield_model.pkl',
    'rb'
))

def crops_yield_prediction(Temperature):
    # Create a dataframe for the model
    new_crops_yield = pd.DataFrame([{
        'Temperature': Temperature,
    }])
    
    # Predict the yield
    predicted_crops_yield = loaded_model.predict(new_crops_yield)
    return predicted_crops_yield[0]

def main():
    st.title('🌾 GEDEON CROPS YIELD PREDICTION SYSTEM 🌾')

    # Input fields
    Temperature = st.text_input('Enter the Temperature (numeric)')
    
    if st.button('Predict yield'):
        try:
            Temperature = float(Temperature)
            
            # Prediction
            predicted_yield = crops_yield_prediction(Temperature)
            st.success(f'The predicted crop yield is: {predicted_yield:.2f} Kg/ha')
        
        except ValueError:
            st.error("Please enter valid numeric values for input.")

if __name__ == '__main__':
    main()
