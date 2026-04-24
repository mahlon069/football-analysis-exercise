# Football Analysis Exercise Report

This report presents the findings from the analysis of international football results from 1872 to 2026.

## Step 1: Load the CSV
The dataset was loaded using the `pandas` library.

```python
import pandas as pd
df = pd.read_csv("results.csv")
df.head()
```

---

## Basic Exploration

### 1. How many matches are in the dataset?
**Answer:** There are **49,287** matches in the dataset.
**Logic:** We use `df.shape[0]` to get the number of rows in the DataFrame.

### 2. What is the earliest and latest year in the data?
**Answer:** The earliest year is **1872** and the latest year is **2026**.
**Logic:** We convert the 'date' column to datetime objects and use `.min()` and `.max()` to find the range.

### 3. How many unique countries are there?
**Answer:** There are **269** unique countries.
**Logic:** We use `df['country'].nunique()` to count distinct values in the country column.

### 4. Which team appears most frequently as home team?
**Answer:** **Brazil** appears most frequently as the home team with **614** appearances.
**Logic:** We use `df['home_team'].value_counts().head(1)` to find the team with the highest count.

---

## Goals Analysis

### 5. What is the average number of goals per match?
**Answer:** The average number of goals per match is **2.94**.
**Logic:** We calculate the sum of home and away scores for each match and then take the mean of this new `total_goals` column.

### 6. What is the highest scoring match?
**Answer:** The highest scoring match was **Australia vs American Samoa (31-0)**.
**Logic:** We find the row where `total_goals` is at its maximum using `idxmax()`.

### 7. Are more goals scored at home or away?
**Answer:** **More goals are scored at home.**
- Total Home Goals: 86,426
- Total Away Goals: 58,192
**Logic:** We sum the `home_score` and `away_score` columns separately and compare the totals.

### 8. What is the most common total goals value?
**Answer:** The most common total goals value is **2.0**.
**Logic:** We use `df['total_goals'].mode()` to find the most frequent value in the total goals column.

---

## Match Results

### 9. What percentage of matches are home wins?
**Answer:** **48.91%** of matches are home wins.
**Logic:** We apply a function to determine the result of each match and then calculate the mean of the boolean series where the result is "Home Win".

### 10. Does home advantage exist?
**Answer:** **Yes, home advantage exists.**
- Home Win: 48.91%
- Away Win: 28.23%
- Draw: 22.86%
**Logic:** Since the percentage of home wins is significantly higher than away wins (nearly double), there is a clear statistical advantage for the home team.

### 11. Which country has the most wins historically?
**Answer:** **Brazil** has the most wins historically with **670** wins.
**Logic:** We determine the winner of each match (home team if home score > away score, and vice versa) and then count the occurrences of each winner.

---

## Visualizations

### Histogram of Goals
The distribution shows that most matches result in 2 to 3 goals, with a long tail for high-scoring games.
![Histogram of Goals](goals_histogram.png)

### Bar Chart of Match Outcomes
This chart visually confirms the home advantage, with "Home Win" being the most frequent outcome.
![Match Outcomes](match_outcomes_bar.png)

### Top 10 Teams by Total Wins
Brazil leads the world in total international wins, followed by other powerhouse nations.
![Top 10 Teams by Total Wins](top_10_winners.png)
