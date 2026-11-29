# ============================================================
# TITLE: IGN
# PROJECT: IGN Game Reviews Analysis
# DATASET: ign.csv
# ============================================================

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

FILE_NAME = "ign.csv"
GRAPH_FOLDER = "graphs"
os.makedirs(GRAPH_FOLDER, exist_ok=True)

# ------------------------------------------------------------
# COMMON SETUP: Load and preprocess the IGN dataset
# ------------------------------------------------------------

def load_data():
    # Step 1: Load CSV file using Pandas
    data = pd.read_csv(FILE_NAME)

    # Step 2: Remove unnecessary index column, if it exists
    if "Unnamed: 0" in data.columns:
        data = data.drop(columns=["Unnamed: 0"])

    # Check missing values in important columns
    print("\nMissing values before handling:")
    print(data[["score", "genre", "platform"]].isnull().sum())

    # Fill numeric score with its mean
    data["score"] = pd.to_numeric(data["score"], errors="coerce")
    data["score"] = data["score"].fillna(data["score"].mean())

    # Fill categorical genre with its mode
    genre_mode = data["genre"].mode()
    if not genre_mode.empty:
        data["genre"] = data["genre"].fillna(genre_mode[0])

         # Platform is checked above; fill missing values with its mode if needed
    platform_mode = data["platform"].mode()
    if not platform_mode.empty:
        data["platform"] = data["platform"].fillna(platform_mode[0])

    # Ensure required data types
    data["score"] = data["score"].astype(float)

    for column in ["release_year", "release_month", "release_day"]:
        data[column] = pd.to_numeric(data[column], errors="coerce")
        data[column] = data[column].fillna(0).astype(int)

    return data

# ============================================================
# SCENARIO 1: DATA LOADING & PREPROCESSING
# ============================================================

# ************************************************************
# 🟢 Scenario 1: Data Loading & Preprocessing
# You are given the ign.csv dataset containing game reviews.
# 👉 Tasks:
# 1. Load the dataset using Pandas.
# 2. Display:
# ○ First 5 rows (head())
# ○ Last 5 rows (tail())
# ○ Shape of dataset
# 3. Remove the unnecessary column:
# ○ "Unnamed: 0" (index column)
# 4. Check for missing values in:
# ○ score, genre, platform
# 5. Handle missing values:
# ○ Fill numeric column score with mean
# ○ Fill categorical column genre with mode
# 6. Ensure correct data types:
# ○ score → float
# ○ release_year, release_month, release_day → integer
# ************************************************************

print("\n================================================")
print("TITLE: IGN")
print("SCENARIO 1: DATA LOADING & PREPROCESSING")
print("================================================")

df = pd.read_csv(FILE_NAME)

# Display first 5 rows
print("\nFirst 5 rows:")
print(df.head())

# Display last 5 rows
print("\nLast 5 rows:")
print(df.tail())

# Display dataset shape
print("\nDataset shape (rows, columns):")
print(df.shape)

# Remove unnecessary index column
if "Unnamed: 0" in df.columns:
    df = df.drop(columns=["Unnamed: 0"])

# Check missing values in score, genre and platform
print("\nMissing values before handling:")
print(df[["score", "genre", "platform"]].isnull().sum())

# Fill score with mean
df["score"] = pd.to_numeric(df["score"], errors="coerce")
df["score"] = df["score"].fillna(df["score"].mean())

# Fill genre with mode
genre_mode = df["genre"].mode()
if not genre_mode.empty:
    df["genre"] = df["genre"].fillna(genre_mode[0])

# Fill platform with mode only if missing values exist
platform_mode = df["platform"].mode()
if not platform_mode.empty:
    df["platform"] = df["platform"].fillna(platform_mode[0])

# Convert score to float and release date columns to integer
df["score"] = df["score"].astype(float)

for column in ["release_year", "release_month", "release_day"]:
    df[column] = pd.to_numeric(df[column], errors="coerce")
    df[column] = df[column].fillna(0).astype(int)

print("\nMissing values after handling:")
print(df[["score", "genre", "platform"]].isnull().sum())

print("\nUpdated data types:")
print(df[["score", "release_year",
          "release_month", "release_day"]].dtypes)

print("\nScenario 1 completed.")

# ============================================================
# SCENARIO 2: LINE GRAPH (SCORE TREND) + SAVE
# ============================================================

# ************************************************************
# 🟢 Scenario 2: Line Graph (Score Trend) + Save
# You want to analyze how game scores change over time.
# 👉 Tasks:
# 1. Group data by release_year.
# 2. Calculate average score per year using Pandas.
# 3. Convert results into NumPy arrays.
# 4. Plot a line graph:
# ○ X-axis → release_year
# ○ Y-axis → average score
# 5. Add:
# ○ Title: "Average Game Score Over Years"
# ○ Axis labels
# 6. Save the graph: plt.savefig("avg_score_trend.png")
# *************************************************************

print("\n================================================")
print("SCENARIO 2: LINE GRAPH - SCORE TREND")
print("================================================")

# Group by release year and calculate average score
yearly_average = df.groupby("release_year")["score"].mean().sort_index()

# Convert grouped results into NumPy arrays
years = yearly_average.index.to_numpy()
average_scores = yearly_average.to_numpy()

# Plot line graph
plt.figure(figsize=(12, 6))
plt.plot(years, average_scores, marker="o", label="Average Score")
plt.title("Average Game Score Over Years")
plt.xlabel("Release Year")
plt.ylabel("Average Score")
plt.grid(True, linestyle="--", alpha=0.5)
plt.legend()
plt.tight_layout()

# Save graph
plt.savefig(os.path.join(GRAPH_FOLDER, "avg_score_trend.png"))
plt.show()

print("\nAverage score by year:")
print(yearly_average)

# ============================================================
# SCENARIO 3: FILTERING + BAR CHART + SAVE
# ============================================================

# ************************************************************
# 🟡 Scenario 3: Filtering + Bar Chart + Save
# You want to compare top platforms.
# 👉 Tasks:
# 1. Filter dataset where:
# ○ score > 7
# 2. Count number of high-rated games per platform.
# 3. Select top 10 platforms using Pandas.
# 4. Convert data into NumPy arrays.
# 5. Plot a bar chart:
# ○ X-axis → platform
# ○ Y-axis → count of games
# 6. Rotate x-axis labels for readability.
# Save the graph: plt.savefig("top_platforms_bar.png")
# *************************************************************

print("\n================================================")
print("SCENARIO 3: FILTERING + TOP PLATFORMS BAR CHART")
print("================================================")

# Filter games with score greater than 7
high_rated_games = df[df["score"] > 7]

# Count high-rated games per platform and select top 10
platform_counts = (
    high_rated_games.groupby("platform")
    .size()
    .sort_values(ascending=False)
    .head(10)
)

# Convert platform names and counts into NumPy arrays
platform_names = platform_counts.index.to_numpy()
game_counts = platform_counts.to_numpy()

print("\nTop 10 platforms with score greater than 7:")
print(platform_counts)

# Plot bar chart
plt.figure(figsize=(12, 6))
plt.bar(platform_names, game_counts)
plt.title("Top 10 Platforms - High Rated Games (Score > 7)")
plt.xlabel("Platform")
plt.ylabel("Number of High-Rated Games")
plt.xticks(rotation=45, ha="right")
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()

# Save graph
plt.savefig(os.path.join(GRAPH_FOLDER, "top_platforms_bar.png"))
plt.show()

# ============================================================
# SCENARIO 4: AGGREGATION + PIE CHART + SAVE
# ============================================================

# ************************************************************
# 🟡 Scenario 4: Aggregation + Pie Chart + Save
# You want to analyze genre distribution.
# 👉 Tasks:
# 1. Count the number of games per genre.
# 2. Select top 5 genres using Pandas.
# 3. Prepare labels and values.
# 4. Plot a pie chart:
# ○ Labels → genre
# ○ Values → count
# 5. Add percentage labels (autopct).
# Save the graph: plt.savefig("genre_distribution.png")
# *************************************************************

print("\n================================================")
print("SCENARIO 4: AGGREGATION + GENRE PIE CHART")
print("================================================")

# Count games in each genre and select top 5
genre_counts = df["genre"].value_counts().head(5)

# Prepare labels and values
genre_labels = genre_counts.index.to_numpy()
genre_values = genre_counts.to_numpy()

print("\nTop 5 game genres:")
print(genre_counts)

# Plot pie chart
plt.figure(figsize=(8, 8))
plt.pie(
    genre_values,
    labels=genre_labels,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Top 5 Game Genres Distribution")
plt.tight_layout()

# Save graph
plt.savefig(os.path.join(GRAPH_FOLDER, "genre_distribution.png"))
plt.show()

# ============================================================
# SCENARIO 5: ADVANCED ANALYSIS + MULTIPLE GRAPHS
# ============================================================

# ************************************************************
# 🔴 Scenario 5: Advanced Analysis + Multiple Graphs
# You are asked to perform a detailed analysis of review patterns.
# 👉 Part 1: Feature Engineering
# 1. Create a new column:
# ○ score_category:
# ■ score >= 9 → "Excellent"
# ■ 7 <= score < 9 → "Good"
# ■ < 7 → "Average"
# 2. Convert editors_choice:
# ○ Y → 1, N → 0
# 👉 Part 2: NumPy Analysis
# 3. Use NumPy to:
# ○ Calculate yearly score growth using np.diff() on average yearly scores
# 👉 Part 3: Visualizations
# 📈 Line Graph
# 4. Plot trend of:
# ○ Average score per release_year
# 📊 Stacked Bar Chart
# 5. Show count of:
# ○ score_category per release_year
# 📉 Histogram
# 6. Plot distribution of:
# ○ score
# 👉 Part 4: Save All Graphs
# plt.savefig("score_trend.png")
# plt.savefig(os.path.join(GRAPH_FOLDER, "score_trend.png"))
# plt.savefig(os.path.join(GRAPH_FOLDER, "score_category_stacked.png"))
# plt.savefig(os.path.join(GRAPH_FOLDER, "score_distribution.png"))
# 👉 Part 5: Insights
# Identify:
# ● Which years had highest scores
# ● Whether high scores increased over time
# ● If editors_choice correlates with high scores
# 🎯 Coverage
# ✔ Pandas:
# ● Cleaning
# ● Grouping
# ● Filtering
# ● Aggregation
# ✔ NumPy:
# ● Array conversion
# ● np.diff()
# ✔ Matplotlib:
# ● Line chart
# ● Bar chart
# ● Pie chart
# ● Histogram
# ● Saving plots
# *************************************************************

print("\n================================================")
print("SCENARIO 5: ADVANCED ANALYSIS + MULTIPLE GRAPHS")
print("================================================")

# PART 1: FEATURE ENGINEERING

# Create score_category using conditions
df["score_category"] = np.select(
    [
        df["score"] >= 9,
        (df["score"] >= 7) & (df["score"] < 9)
    ],
    ["Excellent", "Good"],
    default="Average"
)

# Convert editors_choice Y/N into 1/0
df["editors_choice_numeric"] = (
    df["editors_choice"].astype(str).str.strip().str.upper()
    .map({"Y": 1, "N": 0})
)

print("\nScore category counts:")
print(df["score_category"].value_counts())

print("\nEditors choice numeric counts:")
print(df["editors_choice_numeric"].value_counts(dropna=False))

# PART 2: NUMPY ANALYSIS

# Calculate average score for each release year
yearly_average = df.groupby("release_year")["score"].mean().sort_index()

# Use NumPy diff() to calculate yearly changes
yearly_growth = np.diff(yearly_average.to_numpy())
growth_years = yearly_average.index.to_numpy()[1:]

growth_table = pd.DataFrame({
    "release_year": growth_years,
    "score_growth": yearly_growth
})

print("\nYearly change in average score:")
print(growth_table.to_string(index=False))

if len(yearly_growth) > 0:
    highest_growth_index = np.argmax(yearly_growth)
    lowest_growth_index = np.argmin(yearly_growth)

    print("\nYear with highest increase in average score:",
          growth_years[highest_growth_index])
    print("Highest increase:", yearly_growth[highest_growth_index])

    print("\nYear with largest decrease (or smallest increase):",
          growth_years[lowest_growth_index])
    print("Change:", yearly_growth[lowest_growth_index])


# PART 3A: LINE GRAPH - AVERAGE SCORE PER YEAR

years = yearly_average.index.to_numpy()
average_scores = yearly_average.to_numpy()

plt.figure(figsize=(12, 6))
plt.plot(years, average_scores, marker="o", label="Average Score")
plt.title("Average Game Score Over Years")
plt.xlabel("Release Year")
plt.ylabel("Average Score")
plt.grid(True, linestyle="--", alpha=0.5)
plt.legend()
plt.tight_layout()

# Save graph
plt.savefig(os.path.join(GRAPH_FOLDER, "score_trend.png"))
plt.show()

# PART 3B: STACKED BAR CHART - SCORE CATEGORY PER YEAR

category_by_year = pd.crosstab(
    df["release_year"],
    df["score_category"]
)

# Ensure consistent category order, including categories with zero counts
category_order = ["Average", "Good", "Excellent"]
category_by_year = category_by_year.reindex(
    columns=category_order, fill_value=0
)

category_by_year.plot(
    kind="bar",
    stacked=True,
    figsize=(14, 7)
)

plt.title("Game Score Categories by Release Year")
plt.xlabel("Release Year")
plt.ylabel("Number of Games")
plt.xticks(rotation=90)
plt.legend(title="Score Category")
plt.tight_layout()

# Save graph
plt.savefig(os.path.join(GRAPH_FOLDER, "score_category_stacked.png"))
plt.show()

# PART 3C: HISTOGRAM - SCORE DISTRIBUTION

plt.figure(figsize=(10, 6))
plt.hist(df["score"], bins=20, edgecolor="black")
plt.title("Distribution of Game Scores")
plt.xlabel("Game Score")
plt.ylabel("Number of Games")
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()

# Save graph
plt.savefig(os.path.join(GRAPH_FOLDER, "score_distribution.png"))
plt.show()

# PART 4: INSIGHTS

# Identify years with the highest average scores
top_score_years = yearly_average.sort_values(
    ascending=False
).head(5)

print("\nTop 5 years by average game score:")
print(top_score_years)

# Check whether high scores increased over time
first_average = yearly_average.iloc[0]
last_average = yearly_average.iloc[-1]

print("\nFirst year's average score:", first_average)
print("Latest year's average score:", last_average)

if last_average > first_average:
    print("Overall, average game scores increased from the first to latest year.")
elif last_average < first_average:
    print("Overall, average game scores decreased from the first to latest year.")
else:
    print("Overall, average game scores remained the same.")

# Compare average scores for editors' choices and non-choices
print("\nAverage score by Editors Choice (Y/N):")
print(df.groupby("editors_choice")["score"].mean())

# Compare high-score rates (score >= 7) for Y and N
df["is_high_score"] = (df["score"] >= 7).astype(int)

print("\nHigh-score rate by Editors Choice (Y/N):")
print(df.groupby("editors_choice")["is_high_score"].mean() * 100)

print("\nNote: This comparison shows association, not proof of causation.")


# ------------------------------------------------------------
# PROJECT COMPLETION
# ------------------------------------------------------------

print("\n================================================")
print("IGN PROJECT COMPLETED SUCCESSFULLY")
print("All graphs are saved inside the 'graphs' folder.")
print("================================================")
