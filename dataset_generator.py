
import pandas as pd
import random

data = []

for i in range(500):
    train_id = f"T{100+i}"
    arrival = random.randint(0, 1440)
    departure = arrival + random.randint(10, 40)
    platform = random.randint(1, 5)
    delay = random.randint(0, 20)
    track = random.choice(['A','B','C'])
    passengers = random.randint(100, 800)

    data.append([train_id, arrival, departure, platform, delay, track, passengers])

df = pd.DataFrame(data, columns=[
    "Train_ID","Arrival_Time","Departure_Time",
    "Platform","Delay_Minutes","Track","Passenger_Load"
])

df.to_csv("railway_dataset.csv", index=False)
print("Dataset generated successfully!")
