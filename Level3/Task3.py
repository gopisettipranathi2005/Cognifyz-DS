import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import folium

# Step 1: Load dataset
df = pd.read_csv("Dataset.csv")

# Step 2: Show first 5 rows
print("First 5 rows of dataset:")
print(df.head())

# ---------------------------------------------------
# 1. Create Map using Latitude and Longitude
# ---------------------------------------------------

# Create a map centered around average location
restaurant_map = folium.Map(
    location=[df["Latitude"].mean(), df["Longitude"].mean()],
    zoom_start=5
)

# Add first 100 restaurants as markers (to keep map simple)
for i in range(min(100, len(df))):
    folium.Marker(
        location=[df.loc[i, "Latitude"], df.loc[i, "Longitude"]],
        popup=f"{df.loc[i, 'Restaurant Name']} | Rating: {df.loc[i, 'Aggregate rating']}"
    ).add_to(restaurant_map)

# Save map
restaurant_map.save("restaurant_map.html")
print("\nMap created successfully! Open 'restaurant_map.html' in your browser.")

# ---------------------------------------------------
# 2. Distribution of Restaurants Across Cities
# ---------------------------------------------------

print("\nTop 10 Cities with highest number of restaurants:")
top_cities = df["City"].value_counts().head(10)
print(top_cities)

# Plot top cities
plt.figure(figsize=(10,5))
top_cities.plot(kind='bar')
plt.title("Top 10 Cities with Highest Number of Restaurants")
plt.xlabel("City")
plt.ylabel("Number of Restaurants")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# ---------------------------------------------------
# 3. Distribution of Restaurants Across Countries
# ---------------------------------------------------

print("\nRestaurant distribution by Country Code:")
country_dist = df["Country Code"].value_counts()
print(country_dist)

# Plot top country codes
plt.figure(figsize=(8,5))
country_dist.head(10).plot(kind='bar')
plt.title("Restaurant Distribution by Country Code")
plt.xlabel("Country Code")
plt.ylabel("Number of Restaurants")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# ---------------------------------------------------
# 4. Correlation Between Location and Rating
# ---------------------------------------------------

# Select relevant columns
geo_corr = df[["Latitude", "Longitude", "Aggregate rating"]]

# Correlation matrix
print("\nCorrelation between Latitude, Longitude and Aggregate Rating:")
print(geo_corr.corr())

# Heatmap
plt.figure(figsize=(6,4))
sns.heatmap(geo_corr.corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.show()

# Scatter plot: Latitude vs Rating
plt.figure(figsize=(8,5))
plt.scatter(df["Latitude"], df["Aggregate rating"], alpha=0.5)
plt.title("Latitude vs Aggregate Rating")
plt.xlabel("Latitude")
plt.ylabel("Aggregate Rating")
plt.tight_layout()
plt.show()

# Scatter plot: Longitude vs Rating
plt.figure(figsize=(8,5))
plt.scatter(df["Longitude"], df["Aggregate rating"], alpha=0.5)
plt.title("Longitude vs Aggregate Rating")
plt.xlabel("Longitude")
plt.ylabel("Aggregate Rating")
plt.tight_layout()
plt.show()