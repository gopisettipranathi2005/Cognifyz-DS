import pandas as pd
import matplotlib.pyplot as plt
import os

# Create outputs folder automatically
os.makedirs("outputs", exist_ok=True)

# Load dataset
df = pd.read_csv("Dataset.csv")

# -------------------------------
# 1. Percentage of restaurants that offer table booking
# -------------------------------
table_booking_percent = df["Has Table booking"].value_counts(normalize=True) * 100

print("Percentage of Restaurants with Table Booking:")
print(table_booking_percent)
print()

# -------------------------------
# 2. Percentage of restaurants that offer online delivery
# -------------------------------
online_delivery_percent = df["Has Online delivery"].value_counts(normalize=True) * 100

print("Percentage of Restaurants with Online Delivery:")
print(online_delivery_percent)
print()

# -------------------------------
# 3. Compare average ratings of restaurants with and without table booking
# -------------------------------
avg_rating_table = df.groupby("Has Table booking")["Aggregate rating"].mean()

print("Average Ratings based on Table Booking:")
print(avg_rating_table)
print()

# -------------------------------
# 4. Analyze online delivery availability among different price ranges
# -------------------------------
online_delivery_by_price = pd.crosstab(
    df["Price range"],
    df["Has Online delivery"],
    normalize="index"
) * 100

print("Online Delivery Availability by Price Range (%):")
print(online_delivery_by_price)
print()

# -------------------------------
# Graph 1: Table Booking Percentage
# -------------------------------
plt.figure(figsize=(6, 4))
table_booking_percent.plot(kind="bar")
plt.title("Percentage of Restaurants with Table Booking")
plt.xlabel("Has Table Booking")
plt.ylabel("Percentage")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("outputs/table_booking_percentage.png")
plt.show()

# -------------------------------
# Graph 2: Online Delivery Percentage
# -------------------------------
plt.figure(figsize=(6, 4))
online_delivery_percent.plot(kind="bar")
plt.title("Percentage of Restaurants with Online Delivery")
plt.xlabel("Has Online Delivery")
plt.ylabel("Percentage")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("outputs/online_delivery_percentage.png")
plt.show()

# -------------------------------
# Graph 3: Average Ratings by Table Booking
# -------------------------------
plt.figure(figsize=(6, 4))
avg_rating_table.plot(kind="bar")
plt.title("Average Ratings by Table Booking")
plt.xlabel("Has Table Booking")
plt.ylabel("Average Rating")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("outputs/average_ratings_table_booking.png")
plt.show()

# -------------------------------
# Graph 4: Online Delivery by Price Range
# -------------------------------
plt.figure(figsize=(8, 5))
online_delivery_by_price.plot(kind="bar", stacked=True)
plt.title("Online Delivery Availability by Price Range")
plt.xlabel("Price Range")
plt.ylabel("Percentage")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("outputs/online_delivery_by_price_range.png")
plt.show()

print("Task completed successfully!")
print("All output graphs are saved in the 'outputs' folder.")