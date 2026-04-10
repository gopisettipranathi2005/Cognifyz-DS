import pandas as pd
import matplotlib.pyplot as plt
import os

# Create outputs folder automatically
os.makedirs("outputs", exist_ok=True)

# Load dataset
df = pd.read_csv("Dataset.csv")

# -------------------------------
# 1. Create new feature: Restaurant Name Length
# -------------------------------
df["Restaurant Name Length"] = df["Restaurant Name"].astype(str).apply(len)

# -------------------------------
# 2. Create new feature: Address Length
# -------------------------------
df["Address Length"] = df["Address"].astype(str).apply(len)

# -------------------------------
# 3. Encode Has Table booking (Yes=1, No=0)
# -------------------------------
df["Has Table Booking Encoded"] = df["Has Table booking"].map({"Yes": 1, "No": 0})

# -------------------------------
# 4. Encode Has Online delivery (Yes=1, No=0)
# -------------------------------
df["Has Online Delivery Encoded"] = df["Has Online delivery"].map({"Yes": 1, "No": 0})

# -------------------------------
# 5. Show sample output
# -------------------------------
print("Feature Engineering Completed Successfully!\n")
print("New Features Added:")
print("- Restaurant Name Length")
print("- Address Length")
print("- Has Table Booking Encoded")
print("- Has Online Delivery Encoded")
print()

print("Sample Data with New Features:")
print(df[[
    "Restaurant Name",
    "Restaurant Name Length",
    "Address",
    "Address Length",
    "Has Table booking",
    "Has Table Booking Encoded",
    "Has Online delivery",
    "Has Online Delivery Encoded"
]].head())
print()

# -------------------------------
# 6. Save the processed dataset
# -------------------------------
df.to_csv("outputs/feature_engineered_dataset.csv", index=False)

# -------------------------------
# Graph 1: Distribution of Restaurant Name Length
# -------------------------------
plt.figure(figsize=(8, 5))
plt.hist(df["Restaurant Name Length"], bins=20)
plt.title("Distribution of Restaurant Name Length")
plt.xlabel("Restaurant Name Length")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("outputs/restaurant_name_length_distribution.png")
plt.show()

# -------------------------------
# Graph 2: Distribution of Address Length
# -------------------------------
plt.figure(figsize=(8, 5))
plt.hist(df["Address Length"], bins=20)
plt.title("Distribution of Address Length")
plt.xlabel("Address Length")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("outputs/address_length_distribution.png")
plt.show()

# -------------------------------
# Graph 3: Table Booking Encoded Count
# -------------------------------
plt.figure(figsize=(6, 4))
df["Has Table Booking Encoded"].value_counts().sort_index().plot(kind="bar")
plt.title("Encoded Table Booking Feature")
plt.xlabel("0 = No, 1 = Yes")
plt.ylabel("Count")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("outputs/table_booking_encoded.png")
plt.show()

# -------------------------------
# Graph 4: Online Delivery Encoded Count
# -------------------------------
plt.figure(figsize=(6, 4))
df["Has Online Delivery Encoded"].value_counts().sort_index().plot(kind="bar")
plt.title("Encoded Online Delivery Feature")
plt.xlabel("0 = No, 1 = Yes")
plt.ylabel("Count")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("outputs/online_delivery_encoded.png")
plt.show()

print("Task completed successfully!")
print("Processed dataset and graphs are saved in the 'outputs' folder.")