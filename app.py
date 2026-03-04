import streamlit as st
import pandas as pd
import pickle
import os
from sklearn.ensemble import RandomForestRegressor

st.title("Smart Railway Resource Allocation System")

# Train model if not available
if not os.path.exists("delay_model.pkl"):
    df = pd.read_csv("railway_dataset.csv")
    X = df[['Arrival_Time','Departure_Time','Passenger_Load']]
    y = df['Delay_Minutes']
    
    model = RandomForestRegressor()
    model.fit(X,y)
    
    pickle.dump(model, open("delay_model.pkl","wb"))

# Load model
model = pickle.load(open("delay_model.pkl","rb"))

arrival = st.number_input("Arrival Time")
departure = st.number_input("Departure Time")
passengers = st.number_input("Passenger Load")

if st.button("Predict Delay"):
    prediction = model.predict([[arrival,departure,passengers]])
    st.success(f"Predicted Delay: {prediction[0]:.2f} minutes")