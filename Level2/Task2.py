import pandas as pd
import matplotlib.pyplot as plt
import os

# Create outputs folder automatically
os.makedirs("outputs", exist_ok=True)

# Load dataset
df = pd.read_csv("Dataset.csv")

# -------------------------------
# 1. Determine the most common price range
# -------------------------------
most_common_price_range = df["Price range"].mode()[0]
price_range_counts = df["Price range"].value_counts().sort_index()

print("Most Common Price Range:", most_common_price_range)
print("\nCount of Restaurants in Each Price Range:")
print(price_range_counts)
print()

# -------------------------------
# 2. Calculate average rating for each price range
# -------------------------------
avg_rating_by_price = df.groupby("Price range")["Aggregate rating"].mean()

print("Average Rating for Each Price Range:")
print(avg_rating_by_price)
print()

# -------------------------------
# 3. Identify the color that represents the highest average rating
# -------------------------------
highest_avg_price_range = avg_rating_by_price.idxmax()
highest_avg_rating = avg_rating_by_price.max()

# Filter rows for the price range with highest average rating
highest_price_range_rows = df[df["Price range"] == highest_avg_price_range]

# Find the most common rating color in that price range
highest_rating_color = highest_price_range_rows["Rating color"].mode()[0]

print("Price Range with Highest Average Rating:", highest_avg_price_range)
print("Highest Average Rating:", round(highest_avg_rating, 2))
print("Color Representing Highest Average Rating:", highest_rating_color)
print()

# -------------------------------
# Graph 1: Number of Restaurants by Price Range
# -------------------------------
plt.figure(figsize=(6, 4))
price_range_counts.plot(kind="bar")
plt.title("Most Common Price Range Among Restaurants")
plt.xlabel("Price Range")
plt.ylabel("Number of Restaurants")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("outputs/price_range_distribution.png")
plt.show()

# -------------------------------
# Graph 2: Average Rating by Price Range
# -------------------------------
plt.figure(figsize=(6, 4))
avg_rating_by_price.plot(kind="bar")
plt.title("Average Rating for Each Price Range")
plt.xlabel("Price Range")
plt.ylabel("Average Rating")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("outputs/average_rating_by_price_range.png")
plt.show()

print("Task completed successfully!")
print("All output graphs are saved in the 'outputs' folder.")