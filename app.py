
import streamlit as st
import pickle
import numpy as np

st.title("Smart Railway Resource Allocation System")

model = pickle.load(open("delay_model.pkl","rb"))

arrival = st.number_input("Arrival Time (minutes)")
departure = st.number_input("Departure Time (minutes)")
passengers = st.number_input("Passenger Load")

if st.button("Predict Delay"):
    prediction = model.predict([[arrival, departure, passengers]])
    st.success(f"Predicted Delay: {prediction[0]:.2f} minutes")
