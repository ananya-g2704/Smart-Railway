
import pandas as pd

def detect_conflict(df):
    conflicts = df[df.duplicated(['Arrival_Time','Platform'], keep=False)]
    return conflicts

if __name__ == "__main__":
    df = pd.read_csv("railway_dataset.csv")
    conflicts = detect_conflict(df)
    print(conflicts)
