"""
911 Calls Capstone Project - Exploratory Data Analysis (EDA)

Analyzes emergency (911) call records: top zip codes and townships,
call reasons, and how call volume changes by hour, day and month.
"""
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# In Google Colab you can mount Drive and point to the file there instead:
# from google.colab import drive
# drive.mount('/content/drive')
# DATA_PATH = '/content/drive/My Drive/911.csv'
DATA_PATH = "data/911.csv"

df = pd.read_csv(DATA_PATH)
df.info()
print(df.head(3))

# --------------------------------------------------
# Where do the calls come from?
# --------------------------------------------------
print("Top 5 zip codes for 911 calls:")
print(df["zip"].value_counts().head(5))

print("\nTop 5 townships for 911 calls:")
print(df["twp"].value_counts().head(5))

# --------------------------------------------------
# Reasons for calls
# --------------------------------------------------
# 'title' looks like "EMS: BACK PAINS/INJURY" -> keep the part before ':'
df["reason"] = df["title"].apply(lambda x: x.split(":")[0])
print("\nCalls by reason:")
print(df["reason"].value_counts())

plt.figure()
sns.countplot(x="reason", data=df, hue="reason", palette="viridis", legend=False)
plt.title("911 calls by reason")
plt.show()

# --------------------------------------------------
# Time features
# --------------------------------------------------
df["timeStamp"] = pd.to_datetime(df["timeStamp"])
df["hour"] = df["timeStamp"].dt.hour
df["month"] = df["timeStamp"].dt.month
df["day_of_week"] = df["timeStamp"].dt.dayofweek

day_map = {0: "mon", 1: "tue", 2: "wed", 3: "thu", 4: "fri", 5: "sat", 6: "sun"}
df["day_of_week"] = df["day_of_week"].map(day_map)
day_order = list(day_map.values())

plt.figure()
sns.countplot(x="month", data=df, hue="reason", palette="viridis")
plt.title("911 calls by month and reason")
plt.show()

# --------------------------------------------------
# Heatmaps: when are the busiest times?
# --------------------------------------------------
day_hour = (df.groupby(["day_of_week", "hour"])["reason"]
              .count().unstack().reindex(day_order))
plt.figure(figsize=(12, 6))
sns.heatmap(day_hour, cmap="viridis")
plt.title("911 calls: day of week vs hour")
plt.show()

day_month = (df.groupby(["day_of_week", "month"])["reason"]
               .count().unstack().reindex(day_order))
plt.figure(figsize=(12, 6))
sns.heatmap(day_month, cmap="viridis")
plt.title("911 calls: day of week vs month")
plt.show()
