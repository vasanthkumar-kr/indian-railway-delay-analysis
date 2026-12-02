import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("cleaned_railway_delay.csv")

# Chart 1: Average Delay by Season
season_delay = df.groupby("Season")["Delay_mins"].mean().sort_values(ascending=False)

plt.figure(figsize=(7, 4))
season_delay.plot(kind="bar")
plt.title("Average Delay (Minutes) by Season")
plt.xlabel("Season")
plt.ylabel("Average Delay (mins)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("delay_by_season.png")
plt.close()

# Chart 2: Top 5 Delayed Trains (by Average Delay)
top_trains = df.groupby("Train_name")["Delay_mins"].mean().sort_values(ascending=False).head(5)

plt.figure(figsize=(8, 4))
top_trains.plot(kind="barh")
plt.title("Top 5 Trains by Average Delay (Minutes)")
plt.xlabel("Average Delay (mins)")
plt.ylabel("Train Name")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig("top_5_delayed_trains.png")
plt.close()

print("Charts saved: delay_by_season.png and top_5_delayed_trains.png")