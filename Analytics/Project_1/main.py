# TITLE: RAILWAY_GUAGES
# Project: Railway Gauge Data Analysis
# Dataset: railway_gauges.csv
# Libraries: Pandas, NumPy, Matplotlib
#
# Install required libraries (run once in CMD):
# pip install pandas numpy matplotlib

# ============================================================

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ------------------------------------------------------------
# COMMON SETUP: Load and prepare the railway dataset
# ------------------------------------------------------------

FILE_NAME = "railway_gauges.csv"
GRAPH_FOLDER = "graphs"

# Create graphs folder if it does not already exist
os.makedirs(GRAPH_FOLDER, exist_ok=True)


def load_data():
    """Load the CSV file and prepare numeric gauge columns."""
    data = pd.read_csv(FILE_NAME)

    # Remove extra spaces from column names
    data.columns = data.columns.str.strip()

    # Replace missing values with 0
    data = data.fillna(0)

    # Convert gauge columns into numeric values
    gauge_columns = ["Broad Gauge", "Metre Gauge",
                     "Narrow Gauge", "Total"]

    for column in gauge_columns:
        data[column] = pd.to_numeric(data[column], errors="coerce")

    data[gauge_columns] = data[gauge_columns].fillna(0)

    # Extract the starting year from values such as 2000-01
    data["Year_Number"] = (
        data["Year"].astype(str).str[:4]
    )
    data["Year_Number"] = pd.to_numeric(
        data["Year_Number"], errors="coerce"
    )

    return data

# ============================================================
# SCENARIO 1: BASIC DATA LOADING & CLEANING
# ============================================================

# ****************************************************************************
# 👉 Tasks:
# 1. Load the dataset into a Pandas DataFrame.
# 2. Display the first 5 rows and column names.
# 3. Check for missing values and replace them with 0.
# 4. Convert all gauge columns (Broad, Metre, Narrow, Total) to numeric types.
# ****************************************************************************

print("\n================================================")
print("TITLE: RAILWAY_GUAGES")
print("SCENARIO 1: BASIC DATA LOADING & CLEANING")
print("================================================")

# Step 1: Load the railway CSV file
df = load_data()

# Step 2: Display first 5 rows
print("\nFirst 5 rows:")
print(df.head())

# Display column names
print("\nColumn names:")
print(df.columns.tolist())

# Step 3: Check missing values
print("\nMissing values in each column:")
print(pd.read_csv(FILE_NAME).isnull().sum())

# Missing values are replaced with 0 in load_data()
print("\nDataset after replacing missing values:")
print(df.head())

# Step 4: Display data types after conversion
print("\nData types after conversion:")
print(df[["Broad Gauge", "Metre Gauge",
          "Narrow Gauge", "Total"]].dtypes)

print("\nScenario 1 completed successfully.")

# ============================================================
# SCENARIO 2: SIMPLE VISUALIZATION
# ============================================================

# ***********************************************************************
# 👉 Tasks:
# 1. Extract Year and Total columns.
# 2. Plot a line graph showing Total tracks over years.
# 3. Add:
# ○ Title
# ○ X and Y labels
# 4. Identify whether the trend is increasing or decreasing.
# ************************************************************************

print("\n================================================")
print("SCENARIO 2: SIMPLE VISUALIZATION")
print("================================================")

# Step 1: Extract Year and Total columns
year = df["Year"]
total = df["Total"]

# Step 2: Plot a line graph
plt.figure(figsize=(12, 6))
plt.plot(year, total, marker="o", label="Total Tracks")

# Step 3: Add title and axis labels
plt.title("Railway Total Track Growth Over the Years")
plt.xlabel("Year")
plt.ylabel("Total Railway Tracks")
plt.xticks(rotation=90)
plt.grid(True)
plt.legend()
plt.tight_layout()

# Save graph in graphs folder
plt.savefig(os.path.join(GRAPH_FOLDER,
                         "scenario_2_total_track_growth.png"))
plt.show()

# Step 4: Identify increasing or decreasing trend
first_total = df["Total"].iloc[0]
last_total = df["Total"].iloc[-1]

print("First recorded total:", first_total)
print("Last recorded total:", last_total)

if last_total > first_total:
    print("Overall trend: Increasing")
elif last_total < first_total:
    print("Overall trend: Decreasing")
else:
    print("Overall trend: No overall change")


# ============================================================
# SCENARIO 3: FILTERING + GROUPED BAR CHART
# ============================================================

# ***********************************************************************
# 👉 Tasks:
# 1. Filter the dataset for years after 2000.
# 2. Select Broad Gauge, Metre Gauge, and Narrow Gauge.
# 3. Plot a grouped bar chart comparing all three gauges.
# 4. Add legend and proper labels.
# 5. Identify which gauge dominates in recent years.
# ************************************************************************
print("\n================================================")
print("SCENARIO 3: FILTERING + GROUPED BAR CHART")
print("================================================")

# Step 1: Filter data for years after 2000
recent_df = df[df["Year_Number"] > 2000].copy()

# Step 2: Select the three gauge columns
gauge_columns = ["Broad Gauge", "Metre Gauge", "Narrow Gauge"]
recent_gauges = recent_df[["Year"] + gauge_columns]

print("\nRailway gauge data after 2000:")
print(recent_gauges.to_string(index=False))

# Step 3: Plot grouped bar chart
ax = recent_gauges.set_index("Year").plot(
    kind="bar",
    figsize=(14, 7),
    width=0.8
)

# Step 4: Add legend and proper labels
plt.title("Railway Gauge Comparison After 2000")
plt.xlabel("Year")
plt.ylabel("Track Length")
plt.xticks(rotation=45)
plt.legend(title="Gauge Type")
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()

# Save graph
plt.savefig(os.path.join(GRAPH_FOLDER,
                         "scenario_3_gauge_comparison.png"))
plt.show()

# Step 5: Identify the gauge that dominates in recent years
recent_totals = recent_df[gauge_columns].sum()

print("\nTotal of each gauge after 2000:")
print(recent_totals)

dominant_gauge = recent_totals.idxmax()
print("\nDominant gauge after 2000:", dominant_gauge)

# ============================================================
# SCENARIO 4: FEATURE ENGINEERING + PIE CHART
# ============================================================

# ***********************************************************************
# 👉 Tasks:
# 1. Calculate total sum of each gauge across all years.
# 2. Create a new structure (Series/DataFrame) for totals.
# 3. Plot a pie chart showing percentage contribution.
# 4. Add percentage labels (autopct).
# 5. Interpret which gauge contributes the most.
# ************************************************************************

print("\n================================================")
print("SCENARIO 4: FEATURE ENGINEERING + PIE CHART")
print("================================================")

# Step 1: Calculate the sum of each gauge across all years
gauge_totals = df[
    ["Broad Gauge", "Metre Gauge", "Narrow Gauge"]
].sum()

# Step 2: Create a Pandas Series for gauge totals
print("\nTotal track length of each gauge across all years:")
print(gauge_totals)

# Step 3: Plot pie chart
plt.figure(figsize=(8, 8))
plt.pie(
    gauge_totals,
    labels=gauge_totals.index,
    autopct="%1.1f%%",
    startangle=90
)

# Step 4: Add title and percentage labels
plt.title("Percentage Contribution of Railway Gauge Types")
plt.tight_layout()

# Save graph
plt.savefig(os.path.join(GRAPH_FOLDER,
                         "scenario_4_gauge_contribution_pie.png"))
plt.show()

# Step 5: Identify the gauge with the highest contribution
highest_gauge = gauge_totals.idxmax()

print("\nGauge contributing the most:", highest_gauge)
print("Highest gauge total:", gauge_totals.max())

# ============================================================
# SCENARIO 5: ADVANCED ANALYSIS + MULTIPLE GRAPHS
# ============================================================

# ***********************************************************************
# 👉 Tasks:
# 1. Create new columns:
# ○ % Broad Gauge
# ○ % Metre Gauge
# ○ % Narrow Gauge
# 2. Use NumPy (np.diff) to calculate yearly growth of Total tracks.
# 3. Plot:
# ○ Line graph for all gauges
# ○ Stacked bar chart showing composition
# 4. Highlight:
# ○ Years with highest growth
# ○ Decline in any gauge
# 5. Provide a final conclusion:
# 👉 “Is the railway system shifting towards a single dominant gauge?”
# ************************************************************************

# 🎯 Coverage
# ✔ Data Preprocessing
# ✔ Pandas Operations
# ✔ NumPy Calculations
# ✔ Visualization:
# ● Line graph
# ● Bar chart
# ● Pie chart
# ● Stacked chart
# NOTE: Make sure to save all the graphs in a graphs folder before pushing it to github.

# ****************************************************************************************

print("\n================================================")
print("SCENARIO 5: ADVANCED ANALYSIS + MULTIPLE GRAPHS")
print("================================================")

# Step 1: Create percentage columns for each gauge
gauge_columns = ["Broad Gauge", "Metre Gauge", "Narrow Gauge"]

# Avoid division by zero when calculating percentages
safe_total = df["Total"].replace(0, np.nan)

df["% Broad Gauge"] = (
    df["Broad Gauge"] / safe_total * 100
).fillna(0)

df["% Metre Gauge"] = (
    df["Metre Gauge"] / safe_total * 100
).fillna(0)

df["% Narrow Gauge"] = (
    df["Narrow Gauge"] / safe_total * 100
).fillna(0)

print("\nPercentage columns:")
print(df[["Year", "% Broad Gauge",
          "% Metre Gauge", "% Narrow Gauge"]].to_string(index=False))

# Step 2: Use NumPy diff() to calculate yearly growth of Total
# np.diff() calculates the difference between consecutive values.
yearly_growth = np.diff(df["Total"].to_numpy())

# The first year has no previous year for comparison, so use NaN.
df["Yearly Growth"] = np.nan
df.loc[df.index[1:], "Yearly Growth"] = yearly_growth

print("\nYearly growth in total railway tracks:")
print(df[["Year", "Yearly Growth"]].to_string(index=False))

# Identify the year with the highest growth
highest_growth_position = np.argmax(yearly_growth)
highest_growth = yearly_growth[highest_growth_position]
highest_growth_year = df["Year"].iloc[highest_growth_position + 1]

print("\nYear with highest growth:", highest_growth_year)
print("Highest yearly growth:", highest_growth)

# Step 3A: Line graph for all gauge types
plt.figure(figsize=(13, 6))

for column in gauge_columns:
    plt.plot(df["Year"], df[column], marker="o", label=column)

plt.title("Railway Gauge Trends Over the Years")
plt.xlabel("Year")
plt.ylabel("Track Length")
plt.xticks(rotation=90)
plt.legend(title="Gauge Type")
plt.grid(True)
plt.tight_layout()

# Save line graph
plt.savefig(os.path.join(GRAPH_FOLDER,
                         "scenario_5_gauge_trends_line.png"))
plt.show()

# Step 3B: Stacked bar chart showing gauge composition
plt.figure(figsize=(15, 7))

plt.bar(df["Year"], df["Broad Gauge"], label="Broad Gauge")
plt.bar(df["Year"], df["Metre Gauge"],
        bottom=df["Broad Gauge"], label="Metre Gauge")
plt.bar(
    df["Year"],
    df["Narrow Gauge"],
    bottom=df["Broad Gauge"] + df["Metre Gauge"],
    label="Narrow Gauge"
)

plt.title("Railway Gauge Composition - Stacked Bar Chart")
plt.xlabel("Year")
plt.ylabel("Track Length")
plt.xticks(rotation=90)
plt.legend(title="Gauge Type")
plt.tight_layout()

# Save stacked bar chart
plt.savefig(os.path.join(GRAPH_FOLDER,
                         "scenario_5_stacked_gauge_chart.png"))
plt.show()

# Step 4: Identify decline in any gauge
print("\nDecline analysis:")

for column in gauge_columns:
    gauge_change = np.diff(df[column].to_numpy())
    decline_positions = np.where(gauge_change < 0)[0]

    if len(decline_positions) > 0:
        print("\n", column, "declined in these years:")
        for position in decline_positions:
            decline_year = df["Year"].iloc[position + 1]
            decline_amount = gauge_change[position]
            print(decline_year, "Change:", decline_amount)
    else:
        print(column, "has no yearly decline.")

        # Step 5: Final conclusion
print("\nFINAL CONCLUSION:")

latest_values = df.iloc[-1][gauge_columns]
dominant_latest = latest_values.idxmax()

print("Dominant gauge in the latest year:", dominant_latest)
print("Latest gauge values:")
print(latest_values)

if (
    df["% Broad Gauge"].iloc[-1] >
    df["% Broad Gauge"].iloc[0]
    and df["% Broad Gauge"].iloc[-1] > 50
):
    print("The railway system is shifting towards Broad Gauge dominance.")
else:
    print("Broad Gauge dominance is not confirmed by this percentage test.")

# Display where the graphs are saved
print("\n================================================")
print("PROJECT COMPLETED")
print("All graphs are saved in the 'graphs' folder.")
print("================================================")