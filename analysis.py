
import pandas as pd
import matplotlib.pyplot as plt

# 1. Load dataset
df = pd.read_csv("monthly_sales_practice.csv")

# 2. Inspect dataset
print("First 5 rows:")
print(df.head())

print("\nDataset shape:")
print(df.shape)

print("\nDataset information:")
df.info()

# 3. Handle missing values
print("\nMissing values before cleaning:")
print(df.isnull().sum())

df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].mean()
)

# 4. Remove duplicate records
df = df.drop_duplicates()

# 5. Convert Date column
df["Date"] = pd.to_datetime(
    df["Date"], format="%d-%m-%Y", errors="coerce"
)

df = df.dropna(subset=["Date"])

print(df["Date"].dt.month.unique())


# 6. Remove invalid dates
df = df.dropna(subset=["Date"])

# 7. Check cleaned dataset
print("\nMissing values after cleaning:")
print(df.isnull().sum())

print("\nRemaining duplicates:")
print(df.duplicated().sum())

print("\nStatistical summary:")
print(df.describe())

# 8. Region-wise revenue
region_sales = df.groupby("Region")["Revenue"].sum()
print("\nRegion-wise revenue:")
print(region_sales)

region_sales.plot(kind="bar")
plt.title("Revenue by Region")
plt.show()

# 9. Category-wise revenue
category_sales = df.groupby("Category")["Revenue"].sum()
print("\nCategory-wise revenue:")
print(category_sales)

category_sales.plot(kind="bar")
plt.title("Revenue by Category")
plt.show()

# 10. Monthly revenue
monthly_sales = df.groupby(
    df["Date"].dt.month
)["Revenue"].sum()

print("\nMonthly revenue:")
print(monthly_sales)

monthly_sales.plot(
    kind="line", marker="o", linestyle="-"
)
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(range(1, 13))
plt.show()
print(df["Date"].head(10).to_list())
print(df["Date"].unique())
