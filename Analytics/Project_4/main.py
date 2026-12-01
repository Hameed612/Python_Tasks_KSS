
# ==========================================================
# PROJECT TITLE: HOUSE SALES DATA ANALYSIS AND VISUALIZATION
# ==========================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Find the folder where this Python file is saved
folder = Path(__file__).resolve().parent

# Load the house sales CSV file
csv_file = folder / "kc_house_data.csv"

# Check whether the CSV file exists
if not csv_file.exists():
    print("ERROR: kc_house_data.csv file not found!")
    print("Place the CSV file in the same folder as this Python file.")
    exit()

# Read the dataset using Pandas
df = pd.read_csv(csv_file)


# ==========================================================
# SCENARIO 1: DATA LOADING & BASIC CLEANING
# ==========================================================

print("\n========== SCENARIO 1: DATA LOADING & BASIC CLEANING ==========")

# Q1: Load the dataset using Pandas
# The dataset is loaded using pd.read_csv()
print("Dataset Loaded Successfully!")

# Q2: Display the first 5 rows and column names
print("\nFirst 5 Rows:")
print(df.head())

print("\nColumn Names:")
print(df.columns)

# Q3: Check missing values in selected columns
columns = ["bedrooms", "bathrooms", "sqft_living", "price"]

# Convert selected columns into numeric values
# Invalid values are converted into NaN
for col in columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

print("\nMissing Values Before Cleaning:")
print(df[columns].isnull().sum())

# Q4: Fill missing values using Mode and Mean

# Fill bedrooms with the most common value (Mode)
df["bedrooms"] = df["bedrooms"].fillna(df["bedrooms"].mode()[0])

# Fill bathrooms with the average value (Mean)
df["bathrooms"] = df["bathrooms"].fillna(df["bathrooms"].mean())

# Fill sqft_living with the average value (Mean)
df["sqft_living"] = df["sqft_living"].fillna(df["sqft_living"].mean())

# Fill price with the average value (Mean)
df["price"] = df["price"].fillna(df["price"].mean())

print("\nMissing Values After Cleaning:")
print(df[columns].isnull().sum())

# Q5: Display the data types of selected columns
print("\nData Types:")
print(df[columns].dtypes)

print("\nScenario 1 Completed Successfully!")


# ==========================================================
# SCENARIO 2: LINE GRAPH + SAVE
# ==========================================================

print("\n========== SCENARIO 2: LINE GRAPH ==========")

# Q1: Select id and price columns
house_data = df[["id", "price"]]

# Q2: Take the first 10 rows only
first_10 = house_data.head(10)

print("\nFirst 10 House Records:")
print(first_10)

# Q3: Convert price column into a NumPy array
prices = first_10["price"].to_numpy()

# Create index values from 0 to 9
index = np.arange(len(prices))

# Q4: Plot a line graph
plt.figure(figsize=(8, 5))
plt.plot(index, prices, marker="o", linestyle="-")

# Q5: Add title and axis labels
plt.title("First 10 House Prices")
plt.xlabel("Index (0-9)")
plt.ylabel("Price")

# Add grid to the graph
plt.grid(True)

# Save the graph
plt.savefig(folder / "house_prices_line.png", bbox_inches="tight")

# Display the graph
plt.show()

print("Line graph saved as house_prices_line.png")


# ==========================================================
# SCENARIO 3: FILTERING + BAR CHART + SAVE
# ==========================================================

print("\n========== SCENARIO 3: EXPENSIVE HOUSES ==========")

# Q1: Filter houses where price is greater than 1,000,000
expensive_houses = df[df["price"] > 1000000]

print("\nExpensive Houses:")
print(expensive_houses.head())

# Q2: Count the number of houses according to bedrooms
bedroom_counts = expensive_houses["bedrooms"].value_counts()

# Q3: Select the top 10 bedroom categories
top_bedrooms = bedroom_counts.head(10)

print("\nTop Bedroom Categories in Expensive Houses:")
print(top_bedrooms)

# Q4: Convert bedroom categories and counts into NumPy arrays
bedrooms = top_bedrooms.index.to_numpy()
counts = top_bedrooms.values

# Q5: Plot a bar chart
plt.figure(figsize=(8, 5))
plt.bar(bedrooms.astype(str), counts)

# Add title and axis labels
plt.title("Expensive Houses by Number of Bedrooms")
plt.xlabel("Bedrooms")
plt.ylabel("Number of Houses")

# Rotate X-axis labels
plt.xticks(rotation=45)

# Adjust graph layout
plt.tight_layout()

# Save the graph
plt.savefig(folder / "expensive_houses_bar.png", bbox_inches="tight")

# Display the graph
plt.show()

print("Bar chart saved as expensive_houses_bar.png")


# ==========================================================
# SCENARIO 4: PIE CHART - BEDROOM DISTRIBUTION + SAVE
# ==========================================================

print("\n========== SCENARIO 4: BEDROOM DISTRIBUTION ==========")

# Q1: Count the number of houses by bedrooms
bedroom_distribution = df["bedrooms"].value_counts()

print("\nBedroom Distribution:")
print(bedroom_distribution)

# Q2: Select the top 5 bedroom categories
top_5_bedrooms = bedroom_distribution.head(5)

# Q3: Prepare labels and values for the pie chart
labels = top_5_bedrooms.index.astype(str)
values = top_5_bedrooms.values

# Q4: Plot a pie chart with percentage labels
plt.figure(figsize=(7, 7))
plt.pie(values, labels=labels, autopct="%1.1f%%", startangle=90)

# Add title
plt.title("Top 5 Bedroom Categories Distribution")

# Keep the pie chart circular
plt.axis("equal")

# Q5: Save the graph
plt.savefig(folder / "bedroom_distribution.png", bbox_inches="tight")

# Display the graph
plt.show()

print("Pie chart saved as bedroom_distribution.png")


# ==========================================================
# SCENARIO 5: ADVANCED ANALYSIS + MULTIPLE GRAPHS
# ==========================================================

print("\n========== SCENARIO 5: ADVANCED ANALYSIS ==========")


# ----------------------------------------------------------
# PART 1: FEATURE CREATION - PRICE CATEGORY
# ----------------------------------------------------------

# Q1: Create a new column called Price Category
# Q2: Categorize houses based on their price

# Create a function to categorize house prices
def price_category(price):

    # If price is 1,000,000 or above, it is Luxury
    if price >= 1000000:
        return "Luxury"

    # If price is 500,000 to below 1,000,000, it is Mid Range
    elif price >= 500000:
        return "Mid Range"

    # If price is below 500,000, it is Affordable
    else:
        return "Affordable"

# Apply the function to create a new column
df["Price Category"] = df["price"].apply(price_category)

# Display price category counts
print("\nPrice Category Counts:")
print(df["Price Category"].value_counts())


# ----------------------------------------------------------
# PART 2: NUMPY USAGE - PRICE DIFFERENCES
# ----------------------------------------------------------

# Q3: Convert the price column into a NumPy array
all_prices = df["price"].to_numpy()

# Q4: Calculate price differences using np.diff()
# np.diff() finds the difference between consecutive values
price_diff = np.diff(all_prices)

# Display the first 10 price differences
print("\nFirst 10 Price Differences:")
print(price_diff[:10])


# ----------------------------------------------------------
# PART 3A: LINE GRAPH - PRICE TREND
# ----------------------------------------------------------

# Q5: Plot the price trend for all houses

# Create index values for all houses
house_index = np.arange(len(all_prices))

# Plot the line graph
plt.figure(figsize=(10, 5))
plt.plot(house_index, all_prices)

# Add title and axis labels
plt.title("House Price Trend")
plt.xlabel("House Index")
plt.ylabel("Price")

# Add grid
plt.grid(True)

# Save the graph
plt.savefig(folder / "price_trend.png", bbox_inches="tight")

# Display the graph
plt.show()

print("Line graph saved as price_trend.png")


# ----------------------------------------------------------
# PART 3B: STACKED BAR CHART - PRICE CATEGORY BY BEDROOMS
# ----------------------------------------------------------

# Q6: Count price categories according to bedrooms
# pd.crosstab() creates a table of bedroom and price category counts
category_counts = pd.crosstab(df["bedrooms"], df["Price Category"])

print("\nPrice Category by Bedrooms:")
print(category_counts)

# Q7: Plot a stacked bar chart
category_counts.plot(kind="bar", stacked=True, figsize=(10, 6))

# Add title and axis labels
plt.title("Price Category by Number of Bedrooms")
plt.xlabel("Bedrooms")
plt.ylabel("Number of Houses")

# Rotate X-axis labels
plt.xticks(rotation=45)

# Add legend
plt.legend(title="Price Category")

# Adjust graph layout
plt.tight_layout()

# Save the graph
plt.savefig(folder / "price_category_stacked.png", bbox_inches="tight")

# Display the graph
plt.show()

print("Stacked bar chart saved as price_category_stacked.png")


# ----------------------------------------------------------
# PART 3C: HISTOGRAM - PRICE DISTRIBUTION
# ----------------------------------------------------------

# Q8: Plot the distribution of house prices using a histogram

# Plot the histogram
plt.figure(figsize=(8, 5))
plt.hist(all_prices, bins=30, edgecolor="black")

# Add title and axis labels
plt.title("House Price Distribution")
plt.xlabel("Price")
plt.ylabel("Frequency")

# Add grid on Y-axis
plt.grid(axis="y")

# Save the graph
plt.savefig(folder / "price_histogram.png", bbox_inches="tight")

# Display the graph
plt.show()

print("Histogram saved as price_histogram.png")


# ----------------------------------------------------------
# PART 4: INSIGHTS
# ----------------------------------------------------------

print("\n========== HOUSE SALES DATA INSIGHTS ==========")

# Q9: Which bedroom category has the highest average house price?

# Calculate average price for each bedroom category
average_price_by_bedrooms = df.groupby("bedrooms")["price"].mean()

# Display average prices in descending order
print("\nAverage Price by Bedrooms:")
print(average_price_by_bedrooms.sort_values(ascending=False))

# Find the bedroom category with the highest average price
most_expensive_bedroom = average_price_by_bedrooms.idxmax()

print("\nBedroom Category with Highest Average Price:")
print(most_expensive_bedroom, "Bedrooms")


# Q10: Which price category is most common?

# Count the houses in each price category
price_category_counts = df["Price Category"].value_counts()

# Find the most common price category
most_common_category = price_category_counts.idxmax()

print("\nPrice Category Counts:")
print(price_category_counts)

print("\nMost Common Price Category:")
print(most_common_category)


# Q11: What is the distribution pattern of house prices?

# Calculate skewness to understand the price distribution
price_skewness = df["price"].skew()

print("\nPrice Skewness:")
print(price_skewness)

# Explain the price distribution
if price_skewness > 0:
    print("House prices are Right-Skewed.")
    print("Most houses have lower prices and a few houses have higher prices.")

elif price_skewness < 0:
    print("House prices are Left-Skewed.")
    print("Most houses have higher prices and a few houses have lower prices.")

else:
    print("House prices are approximately Normally Distributed.")


# Display overall price statistics
print("\nHouse Price Summary:")
print(df["price"].describe())


# ==========================================================
# PROJECT COMPLETED
# ==========================================================

print("\n==========================================================")
print("HOUSE SALES DATA ANALYSIS COMPLETED SUCCESSFULLY!")
print("==========================================================")

print("\nAll 6 graphs are saved in the project folder:")
print("1. house_prices_line.png")
print("2. expensive_houses_bar.png")
print("3. bedroom_distribution.png")
print("4. price_trend.png")
print("5. price_category_stacked.png")
print("6. price_histogram.png")
