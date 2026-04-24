import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the CSV
df = pd.read_csv("results.csv")

# Preprocessing
df["total_goals"] = df["home_score"] + df["away_score"]

def match_result(row):
    if row["home_score"] > row["away_score"]:
        return "Home Win"
    elif row["home_score"] < row["away_score"]:
        return "Away Win"
    else:
        return "Draw"
df["result"] = df.apply(match_result, axis=1)

def get_winner(row):
    if row["home_score"] > row["away_score"]:
        return row["home_team"]
    elif row["home_score"] < row["away_score"]:
        return row["away_team"]
    else:
        return None
df["winner"] = df.apply(get_winner, axis=1)

# Set style
sns.set_theme(style="whitegrid")

# 1. Histogram of goals
plt.figure(figsize=(10, 6))
df["total_goals"].hist(bins=15, color='skyblue', edgecolor='black')
plt.title("Distribution of Goals Per Match")
plt.xlabel("Total Goals")
plt.ylabel("Frequency")
plt.savefig("goals_histogram.png")
plt.close()

# 2. Bar chart of match outcomes
plt.figure(figsize=(10, 6))
df["result"].value_counts().plot(kind='bar', color=['green', 'red', 'blue'])
plt.title("Distribution of Match Outcomes")
plt.xlabel("Outcome")
plt.ylabel("Number of Matches")
plt.xticks(rotation=0)
plt.savefig("match_outcomes_bar.png")
plt.close()

# 3. Top 10 teams by total wins
plt.figure(figsize=(12, 8))
top_10_winners = df["winner"].value_counts().head(10)
top_10_winners.plot(kind='barh', color='gold').invert_yaxis()
plt.title("Top 10 Teams by Total Wins")
plt.xlabel("Number of Wins")
plt.ylabel("Team")
plt.savefig("top_10_winners.png")
plt.close()

print("Visualizations saved as goals_histogram.png, match_outcomes_bar.png, and top_10_winners.png")
