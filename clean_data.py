import pandas as pd

# 1. Load dataset
df = pd.read_csv("indian_railway_delay_data_.csv")

# 2. Quick look at shape & columns
print("Rows, Columns:", df.shape)
print("Columns:", df.columns.tolist())
print("\nMissing values:\n", df.isnull().sum())

# 3. Fix column typo & remove duplicate rows
df = df.rename(columns={"Dealy_min": "Delay_raw"})
df = df.drop_duplicates()

# 4. Convert 'HH:MM:SS' delay string into total delay minutes (number)
def to_minutes(val):
    try:
        h, m, s = map(int, str(val).strip().split(":"))
        return h * 60 + m + (s / 60)
    except:
        return None

df["Delay_mins"] = df["Delay_raw"].apply(to_minutes)

# 5. Extract Year & Month from Date
df["Date_clean"] = pd.to_datetime(df["Date"], errors="coerce")
df["Year"] = df["Date_clean"].dt.year

# 6. Save cleaned dataset
df.to_csv("cleaned_railway_delay.csv", index=False)
print("\nSaved cleaned_railway_delay.csv successfully!")