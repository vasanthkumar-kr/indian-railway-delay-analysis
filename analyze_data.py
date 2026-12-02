import pandas as pd

df = pd.read_csv("cleaned_railway_delay.csv")

print("Average Delay (mins):", round(df["Delay_mins"].mean(), 2))
print("Max Delay (mins):", df["Delay_mins"].max())

print("\nAverage Delay by Season:")
print(df.groupby("Season")["Delay_mins"].mean().sort_values(ascending=False))

print("\nTop 5 Trains by Average Delay:")
print(df.groupby("Train_name")["Delay_mins"].mean().sort_values(ascending=False).head(5))