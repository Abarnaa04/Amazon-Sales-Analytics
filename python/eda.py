import pandas as pd

df = pd.read_csv("dataset/cleaned_sales.csv")

print("="*50)
print("DATASET OVERVIEW")
print("="*50)

print(df.head())

print("\nDataset Shape:", df.shape)

print("\nAverage Rating:", round(df["rating"].mean(),2))

print("\nHighest Rated Product:")
print(df.loc[df["rating"].idxmax()][["product_name","rating"]])

print("\nMost Expensive Product:")
print(df.loc[df["actual_price"].idxmax()][["product_name","actual_price"]])

print("\nTop Categories:")
print(df["category"].value_counts().head(10))

print("\nAverage Discount:")
print(df["discount_percentage"].mean())