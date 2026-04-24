import pandas as pd

# Load the CSV
df = pd.read_csv("results.csv")

# 1. How many matches are in the dataset?
num_matches = df.shape[0]
print(f"1. Number of matches: {num_matches}")

# 2. What is the earliest and latest year in the data?
df['date'] = pd.to_datetime(df['date'])
earliest_year = df['date'].min().year
latest_year = df['date'].max().year
print(f"2. Earliest year: {earliest_year}, Latest year: {latest_year}")

# 3. How many unique countries are there?
num_countries = df['country'].nunique()
print(f"3. Number of unique countries: {num_countries}")

# 4. Which team appears most frequently as home team?
top_home_teams = df['home_team'].value_counts().head(1)
print(f"4. Most frequent home team:\n{top_home_teams}")
