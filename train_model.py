
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
import pickle

df = pd.read_csv("railway_dataset.csv")

X = df[['Arrival_Time','Departure_Time','Passenger_Load']]
y = df['Delay_Minutes']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = RandomForestRegressor()
model.fit(X_train, y_train)

with open("delay_model.pkl","wb") as f:
    pickle.dump(model,f)

print("Model trained and saved!")
