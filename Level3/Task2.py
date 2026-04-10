import pandas as pd

# Load dataset
df = pd.read_csv("Dataset.csv")

# Select numerical columns only
num_cols = df.select_dtypes(include=['int64', 'float64'])

# Mean
print("\nMean:")
print(num_cols.mean())

# Median
print("\nMedian:")
print(num_cols.median())

# Standard Deviation:
print("\nStandard Deviation:")
print(num_cols.std())

# Full statistics
print("\nFull Statistics:")
print(num_cols.describe())

# Country Code distribution
print("\nCountry Code Distribution:")
print(df["Country Code"].value_counts())

# Top 10 Cities
print("\nTop 10 Cities:")
print(df["City"].value_counts().head(10))

# Top 10 Cuisine combinations
print("\nTop 10 Cuisine Combinations:")
print(df["Cuisines"].value_counts().head(10))

# Top 10 individual cuisines
cuisines = df["Cuisines"].dropna().str.split(", ")
all_cuisines = cuisines.explode()

print("\nTop 10 Individual Cuisines:")
print(all_cuisines.value_counts().head(10))