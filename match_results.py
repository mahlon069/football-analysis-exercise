import pandas as pd

# Load the CSV
df = pd.read_csv("results.csv")

# Create match outcome
def match_result(row):
    if row["home_score"] > row["away_score"]:
        return "Home Win"
    elif row["home_score"] < row["away_score"]:
        return "Away Win"
    else:
        return "Draw"

df["result"] = df.apply(match_result, axis=1)

# 9. What percentage of matches are home wins?
home_win_pct = (df["result"] == "Home Win").mean() * 100
print(f"9. Percentage of home wins: {home_win_pct:.2f}%")

# 10. Does home advantage exist?
# Home advantage exists if Home Win % is significantly higher than Away Win %
away_win_pct = (df["result"] == "Away Win").mean() * 100
draw_pct = (df["result"] == "Draw").mean() * 100
print(f"10. Home Win: {home_win_pct:.2f}%, Away Win: {away_win_pct:.2f}%, Draw: {draw_pct:.2f}%")
if home_win_pct > away_win_pct:
    print("Yes, home advantage exists as home wins are more frequent than away wins.")
else:
    print("No clear home advantage based on win percentages.")

# 11. Which country has the most wins historically?
# We need to count wins for each team regardless of whether they were home or away
def get_winner(row):
    if row["home_score"] > row["away_score"]:
        return row["home_team"]
    elif row["home_score"] < row["away_score"]:
        return row["away_team"]
    else:
        return None

df["winner"] = df.apply(get_winner, axis=1)
most_wins = df["winner"].value_counts().head(1)
print(f"11. Team with most wins:\n{most_wins}")
