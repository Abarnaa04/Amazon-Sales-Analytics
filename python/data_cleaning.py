import pandas as pd

print("=" * 50)
print("AMAZON PRODUCT DATASET")
print("=" * 50)

df = pd.read_csv("dataset/amazon.csv")

print("\nOriginal Shape:")
print(df.shape)

print("\nDuplicate Rows:", df.duplicated().sum())
df.drop_duplicates(inplace=True)

print("\nMissing Values:")
print(df.isnull().sum())

# Fill missing values
df["rating_count"] = df["rating_count"].fillna(0)

# Clean price columns
df["discounted_price"] = (
    df["discounted_price"]
    .astype(str)
    .str.replace("₹", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)

df["actual_price"] = (
    df["actual_price"]
    .astype(str)
    .str.replace("₹", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)

# Discount %
df["discount_percentage"] = (
    df["discount_percentage"]
    .astype(str)
    .str.replace("%", "", regex=False)
    .astype(float)
)

# Rating
df["rating"] = pd.to_numeric(df["rating"], errors="coerce")

# Rating Count
df["rating_count"] = (
    df["rating_count"]
    .astype(str)
    .str.replace(",", "", regex=False)
)

df["rating_count"] = pd.to_numeric(df["rating_count"], errors="coerce").fillna(0)

print("\nFinal Shape:")
print(df.shape)

df.to_csv("dataset/cleaned_sales.csv", index=False)

print("\nCleaning Completed Successfully!")