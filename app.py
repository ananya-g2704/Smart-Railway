import streamlit as st
import pandas as pd
import pickle
import os
from sklearn.ensemble import RandomForestRegressor

st.title("🚆 Smart Railway Resource Allocation System")

# Load dataset
df = pd.read_csv("railway_dataset.csv")

# Train model automatically if not available
if not os.path.exists("delay_model.pkl"):
    X = df[['Arrival_Time','Departure_Time','Passenger_Load']]
    y = df['Delay_Minutes']

    model = RandomForestRegressor()
    model.fit(X, y)

    with open("delay_model.pkl","wb") as f:
        pickle.dump(model,f)

# Load model
with open("delay_model.pkl","rb") as f:
    model = pickle.load(f)

st.header("Predict Train Delay")

arrival = st.number_input("Arrival Time (minutes)",0,1440)
departure = st.number_input("Departure Time (minutes)",0,1440)
passengers = st.number_input("Passenger Load",0,1000)

if st.button("Predict Delay"):
    prediction = model.predict([[arrival,departure,passengers]])
    st.success(f"Predicted Delay: {prediction[0]:.2f} minutes")