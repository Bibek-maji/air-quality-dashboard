import pandas as pd

df=pd.read_csv("city_day.csv")
# number of row and column
print(df.shape)
#first 5 rows
print(df.head())
#informaton about the csv file(data types)
df.info()
print(df.isna().sum())         # missing values per column
print(df["City"].nunique())    # number of cities
print(df["Date"].min(), df["Date"].max()) #It shows the earliest and latest dates in your data, so you know what period it covers.


#DATA PROCESSING PART
#it remove duplicate rows
df=df.drop_duplicates()
#it keeps the row having AQi values
df=df.dropna(subset=["AQI"])
# add year and month columns
df["Date"] = pd.to_datetime(df["Date"], format="mixed", dayfirst=False, errors="coerce")
print("Bad dates:", df["Date"].isna().sum())
print(df["Date"].head())
df["Year"] = df["Date"].dt.year
df["Month"] = df["Date"].dt.month

# save the cleaned data
df.to_csv("clean_city_day.csv", index=False)
print("Cleaned shape:", df.shape)

# 1. Which cities are most polluted?
print(df.groupby("City")["AQI"].mean().sort_values(ascending=False).head(10))

# 2. Which months are worst?
print(df.groupby("Month")["AQI"].mean().round(1))

# 3. Is pollution changing over the years?
print(df.groupby("Year")["AQI"].mean().round(1))
