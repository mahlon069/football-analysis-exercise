import pandas as pd

# Load the CSV
df = pd.read_csv("results.csv")

# Create total goals
df["total_goals"] = df["home_score"] + df["away_score"]

# 5. What is the average number of goals per match?
avg_goals = df["total_goals"].mean()
print(f"5. Average goals per match: {avg_goals:.2f}")

# 6. What is the highest scoring match?
highest_scoring = df.loc[df["total_goals"].idxmax()]
print(f"6. Highest scoring match: {highest_scoring['home_team']} vs {highest_scoring['away_team']} ({highest_scoring['home_score']}-{highest_scoring['away_score']})")

# 7. Are more goals scored at home or away?
total_home_goals = df["home_score"].sum()
total_away_goals = df["away_score"].sum()
print(f"7. Total Home Goals: {total_home_goals}, Total Away Goals: {total_away_goals}")
if total_home_goals > total_away_goals:
    print("More goals are scored at home.")
else:
    print("More goals are scored away.")

# 8. What is the most common total goals value?
most_common_goals = df["total_goals"].mode()[0]
print(f"8. Most common total goals value: {most_common_goals}")
