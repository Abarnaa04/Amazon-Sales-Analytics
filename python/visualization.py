import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("dataset/cleaned_sales.csv")

# -----------------------------------
# 1. Rating Distribution
# -----------------------------------
plt.figure(figsize=(6,4))
plt.hist(df["rating"], bins=10, color="skyblue", edgecolor="black")
plt.title("Rating Distribution")
plt.xlabel("Rating")
plt.ylabel("Count")
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig("output/rating_distribution.png")
plt.close()

# -----------------------------------
# 2. Top 10 Categories
# -----------------------------------
top_categories = df["category"].value_counts().head(10)

plt.figure(figsize=(10,5))
top_categories.plot(kind="bar", color="orange")
plt.title("Top 10 Categories")
plt.xlabel("Category")
plt.ylabel("Number of Products")
plt.xticks(rotation=45, ha="right")
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig("output/top_categories.png")
plt.close()

# -----------------------------------
# 3. Discount Distribution
# -----------------------------------
plt.figure(figsize=(6,4))
plt.hist(df["discount_percentage"], bins=10, color="green", edgecolor="black")
plt.title("Discount Distribution")
plt.xlabel("Discount Percentage")
plt.ylabel("Count")
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig("output/discount_distribution.png")
plt.close()

# -----------------------------------
# 4. Average Price by Category
# -----------------------------------
sales_by_category = (
    df.groupby("category")["actual_price"]
    .mean()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(12,5))
sales_by_category.plot(kind="bar", color="purple")
plt.title("Average Price by Category")
plt.xlabel("Category")
plt.ylabel("Average Price")
plt.xticks(rotation=45, ha="right")
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig("output/sales_by_category.png")
plt.close()

# -----------------------------------
# 5. Top Rated Products
# -----------------------------------
top_products = df.sort_values(by="rating", ascending=False).head(10)

plt.figure(figsize=(12,5))
plt.bar(top_products["product_name"], top_products["rating"], color="red")
plt.title("Top Rated Products")
plt.xlabel("Product Name")
plt.ylabel("Rating")
plt.xticks(rotation=90)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig("output/top_rated_products.png")
plt.close()

print("=" * 50)
print("Charts Created Successfully!")
print("=" * 50)
print("Generated Files:")
print("1. rating_distribution.png")
print("2. top_categories.png")
print("3. discount_distribution.png")
print("4. sales_by_category.png")
print("5. top_rated_products.png")
print("=" * 50)