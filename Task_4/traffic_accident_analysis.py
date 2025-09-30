import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load only needed columns + limit rows
use_cols = ["ID", "Severity", "Start_Time", "City", "State", "Weather_Condition", "Visibility(mi)", "Sunrise_Sunset"]
df = pd.read_csv("us_accidents.csv", usecols=use_cols, nrows=500000, low_memory=False)

# Convert datetime
df["Start_Time"] = pd.to_datetime(df["Start_Time"], errors="coerce")
df["Hour"] = df["Start_Time"].dt.hour

# Categorize Time of Day
time_bins = [0, 6, 12, 18, 24]
time_labels = ["Night (0-6)", "Morning (6-12)", "Afternoon (12-18)", "Evening (18-24)"]
df["Time_of_Day"] = pd.cut(df["Hour"], bins=time_bins, labels=time_labels, right=False)

# Plot
plt.figure(figsize=(8,5))
sns.countplot(x="Time_of_Day", data=df, order=time_labels, palette="coolwarm")
plt.title("Accidents by Time of Day")
plt.xlabel("Time of Day")
plt.ylabel("Number of Accidents")
plt.show()
