import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset (make sure file is in same folder as Task1.py)
df = pd.read_csv(r"C:\Users\Gopishetti Pragathi\OneDrive\Desktop\COGNIFYZ\Dataset.csv", encoding='latin-1')

# 1. Number of rows and columns
print("===== DATASET SHAPE =====")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# 2. First 5 rows
print("\n===== FIRST 5 ROWS =====")
print(df.head())

# 3. Missing values
print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

# 4. Handle missing values
# Fill numeric columns with median
num_cols = df.select_dtypes(include=['int64', 'float64']).columns
for col in num_cols:
    if df[col].isnull().sum() > 0:
        df[col] = df[col].fillna(df[col].median())

# Fill object columns with mode
cat_cols = df.select_dtypes(include=['object']).columns
for col in cat_cols:
    if df[col].isnull().sum() > 0:
        df[col] = df[col].fillna(df[col].mode()[0])

print("\n===== MISSING VALUES AFTER HANDLING =====")
print(df.isnull().sum())

# 5. Data types
print("\n===== DATA TYPES =====")
print(df.dtypes)

# 6. Target variable analysis
if "Aggregate rating" in df.columns:
    print("\n===== AGGREGATE RATING DISTRIBUTION =====")
    print(df["Aggregate rating"].value_counts().sort_index())

    plt.figure(figsize=(10,5))
    sns.countplot(x="Aggregate rating", data=df, order=sorted(df["Aggregate rating"].unique()))
    plt.title("Distribution of Aggregate Rating")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("aggregate_rating_distribution.png")
    plt.show()

    print("\nObservation: If some ratings appear much more than others, class imbalance exists.")
else:
    print("\nColumn 'Aggregate rating' not found in dataset.")