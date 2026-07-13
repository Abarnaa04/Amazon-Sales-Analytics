# 📊 Amazon Product Analytics Dashboard

## 📌 Project Overview

This project focuses on analyzing Amazon product data using **Python, SQL, and Power BI**. The objective is to clean the dataset, perform exploratory data analysis (EDA), generate business insights using SQL, and build an interactive dashboard for better decision-making.

---

## 📸 Dashboard Preview

![Dashboard Preview](dashboard/dashboard_preview.png)

---

## 📂 Dataset

**Source:** Kaggle

The dataset contains:

- Product Name
- Category
- Actual Price
- Discounted Price
- Discount Percentage
- Rating
- Rating Count
- Product Description
- Review Title
- Review Content

---

## 🛠 Technologies Used

- Python
- Pandas
- Matplotlib
- SQLite (SQL)
- Power BI
- VS Code
- Git & GitHub

---

## 📊 Project Workflow

### 1️⃣ Data Cleaning

- Removed duplicate records
- Filled missing values
- Converted price columns into numeric format
- Converted rating columns into numeric format
- Saved cleaned dataset as **cleaned_sales.csv**

---

### 2️⃣ Exploratory Data Analysis (EDA)

Performed analysis on:

- Dataset Overview
- Average Rating
- Highest Rated Products
- Most Expensive Products
- Top Categories
- Average Discount

---

### 3️⃣ Data Visualization

Generated visualizations for:

- Rating Distribution
- Discount Distribution
- Sales by Category
- Top Categories
- Top Rated Products
- Profit by Category

---

### 4️⃣ SQL Analysis

Generated business insights using SQL:

- Total Products
- Average Rating
- Top Rated Products
- Category-wise Product Count
- Highest Discount Products
- Premium Products
- Category-wise Average Rating

---

### 5️⃣ Power BI Dashboard

Dashboard includes:

- 📦 Total Products KPI
- ⭐ Average Rating KPI
- 🏷 Average Discount KPI
- 📈 Rating Distribution
- 📊 Average Price by Category
- 🥧 Price Distribution by Rating
- 📉 Average Discount by Rating
- 🎛 Interactive Category Filter (Slicer)

---

## 📁 Project Structure

```text
Amazon_Sales_Analytics/
│
├── dashboard/
│   ├── Amazon_Product_Analytics.pbix
│   └── dashboard_preview.png
│
├── dataset/
│   ├── amazon.csv
│   ├── amazon.db
│   └── cleaned_sales.csv
│
├── output/
│   ├── rating_distribution.png
│   ├── discount_distribution.png
│   ├── sales_by_category.png
│   ├── top_categories.png
│   ├── top_rated_products.png
│   └── profit_by_category.png
│
├── python/
│   ├── data_cleaning.py
│   ├── eda.py
│   └── visualization.py
│
├── sql/
│   └── amazon_analysis.sql
│
├── README.md
├── requirements.txt
└── image.png
```

---

## 📈 Business Insights

- Products with higher ratings generally receive more customer reviews.
- Several products offer discounts greater than **50%**.
- Home & Kitchen and Electronics categories contain the highest number of products.
- Premium products are priced above **₹10,000**.
- Average ratings help identify customer satisfaction across different product categories.

---

## 🚀 Future Improvements

- Sentiment Analysis using customer reviews
- Machine Learning-based Sales Prediction
- Interactive Web Dashboard using Streamlit
- Real-time Product Recommendation System

---

## 👩‍💻 Author

**Abarnaa R**

**B.Tech – Artificial Intelligence & Data Science**

GitHub: https://github.com/Abarnaa04

---

⭐ If you found this project useful, consider giving it a **Star ⭐** on GitHub.