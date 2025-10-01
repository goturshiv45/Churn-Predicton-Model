# -*- coding: utf-8 -*-
"""
Telecom Customer Churn Prediction Dashboard with Custom Styling
Created by: Tast
"""

import streamlit as st
import pickle

# Load model
load = open("lgbm_class.pkl", "rb")
model = pickle.load(load)


# Prediction function
def predict(account_len, voice_mail_plan, voice_mail_message, day_mins, evening_mins, night_mins,
            international_mins, customer_service_calls, international_plan, day_calls, day_charge,
            evening_calls, evening_charge, night_calls, night_charge, international_calls, international_charge,
            total_charge):
    
    prediction = model.predict([[account_len, voice_mail_plan, voice_mail_message, day_mins, evening_mins,
                                 night_mins, international_mins, customer_service_calls, international_plan,
                                 day_calls, day_charge, evening_calls, evening_charge, night_calls, night_charge,
                                 international_calls, international_charge, total_charge]])
    return prediction[0]  # return 0 or 1


        
        
        

# Main Streamlit app
def main():
    # Custom styled title and subtitle
    st.markdown("""
        <div style="text-align: center; background-color: #f0f8ff; padding: 20px; border-radius:10px;">
            <h1 style="color: #1f77b4;">📊 Telecom Customer Churn Prediction</h1>
            <p style="color: #555555; font-size:16px;">Predict whether a customer will stay or leave</p>
        </div>
        <br>
    """, unsafe_allow_html=True)
    
    # Input fields (stacked vertically)
    account_len = st.number_input("Account Length", min_value=0, value=0)
    
    voice_mail_plan = st.radio("Voicemail Plan", [0,1], format_func=lambda x: "Yes" if x==1 else "No")
    voice_mail_message = st.number_input("Number of Voicemail Messages", min_value=0, value=0)
    
    day_mins = st.number_input("Day Minutes Used", min_value=0.0, value=0.0)
    evening_mins = st.number_input("Evening Minutes Used", min_value=0.0, value=0.0)
    night_mins = st.number_input("Night Minutes Used", min_value=0.0, value=0.0)
    international_mins = st.number_input("International Minutes Used", min_value=0.0, value=0.0)
    
    customer_service_calls = st.number_input("Customer Service Calls", min_value=0, value=0)
    international_plan = st.radio("International Plan", [0,1], format_func=lambda x: "Yes" if x==1 else "No")
    
    day_calls = st.number_input("Day Calls", min_value=0, value=0)
    day_charge = st.number_input("Day Charge", min_value=0.0, value=0.0)
    
    evening_calls = st.number_input("Evening Calls", min_value=0, value=0)
    evening_charge = st.number_input("Evening Charge", min_value=0.0, value=0.0)
    
    night_calls = st.number_input("Night Calls", min_value=0, value=0)
    night_charge = st.number_input("Night Charge", min_value=0.0, value=0.0)
    
    international_calls = st.number_input("International Calls", min_value=0, value=0)
    international_charge = st.number_input("International Charge", min_value=0.0, value=0.0)
    
    total_charge = st.number_input("Total Charge", min_value=0.0, value=0.0)
    
    st.markdown("<hr style='border:1px solid #d3d3d3'>", unsafe_allow_html=True)
    
    st.markdown("""
    <div style="text-align: center;">
        <style>
            div.stButton > button:first-child {
                width: 200px;  /* Optional: set button width */
            }
        </style>
    """, unsafe_allow_html=True)
    
    
    # Predict button
    if st.button("Predict"):
        result = predict(account_len, voice_mail_plan, voice_mail_message, day_mins, evening_mins,
                         night_mins, international_mins, customer_service_calls, international_plan,
                         day_calls, day_charge, evening_calls, evening_charge, night_calls, night_charge,
                         international_calls, international_charge, total_charge)
        
        # Custom styled result
        if result == 0:
            st.markdown("""
                <div style="text-align:center; padding:20px; border-radius:10px; background-color:#d4edda; color:#155724;">
                    ✅ Customer Stays
                </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
                <div style="text-align:center; padding:20px; border-radius:10px; background-color:#f8d7da; color:#721c24;">
                    ⚠️ Customer Leaves
                </div>
            """, unsafe_allow_html=True)

if __name__ == '__main__':
    main()
