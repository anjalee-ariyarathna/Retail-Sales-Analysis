import pandas as pd
import numpy as np

df = pd.read_csv("Sample - Superstore.csv", encoding="latin1")

print(df.head())
print(df.shape)
print(df.info())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# Remove duplicate records
df.drop_duplicates(inplace=True)

# Convert date columns into datetime
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])

# Check data types
print("\nUpdated Data Types:")
print(df.dtypes)

print("\nData Cleaning Completed!")


print("Dataset Columns:")
print(df.columns.tolist())

print("\nFirst 5 Records:")
print(df.head())


#Step 11 ,
#Total sales

total_sales = df['Sales'].sum()
print(f"\nTotal Sales: ${total_sales:,.2f}")


#total profit

total_profit = df['Profit'].sum()
print("Total Profit:", total_profit)


#sales by category
category_sales = df.groupby("Category")["Sales"].sum()
print("\nSales by Category:")
print(category_sales)


#profit by category
category_profit = df.groupby("Category")["Profit"].sum()
print("\nProfit by Category:")
print(category_profit)

#visyalization of the data
import matplotlib.pyplot as plt 

category_sales = df.groupby("Category")["Sales"].sum()
plt.figure(figsize = (8,5))
category_sales.plot(kind = "bar")


plt.title("Sales by Produt Category")
plt.xlabel ("Product Category")
plt.ylabel("Total Sales")
plt.xticks(rotation = 0)

plt.tight_layout()
plt.show()
plt.savefig("monthly_sales_trend.png",dpi =300,bbox_inches ="tight")


#profit by product category
category_profit = df.groupby("Category")["Profit"].sum()

plt.figure(figsize=(8, 5))
category_profit.plot(kind="bar")

plt.title("Profit by Product Category")
plt.xlabel("Category")
plt.ylabel("Total Profit")
plt.xticks(rotation=0)

plt.tight_layout()
plt.show()




#monthly sales trend
df["Order Date"] = pd.to_datetime(df["Order Date"])

monthly_sales = df.groupby(
    df["Order Date"].dt.to_period("M")
)["Sales"].sum()

plt.figure(figsize=(12, 5))
monthly_sales.plot(kind="line")

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")


plt.tight_layout()
plt.show()



# highest sale region
region_sales = df.groupby("Region")["Sales"].sum()

print("\nSales by Region:")
print(region_sales)

region_sales = df.groupby("Region")["Sales"].sum()
plt.figure(figsize=(8,5))
region_sales.plot(kind = "bar")

plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.xticks(rotation = 0)

plt.tight_layout()
plt.show()

segment_sales = df.groupby("Segment")["Sales"].sum()
print("\nSales by Customer Segment :")
print(segment_sales)

product_sales = df.groupby("Product Name")["Sales"].sum()
top_10_products = product_sales.sort_values(ascending = False).head(10)


print("\nTop 10 Products by Sales:")
print(top_10_products )

plt.figure(figsize=(12,6))
top_10_products.plot(kind="bar")
plt.title("Top 10 Products by Sales")
plt.xlabel("Product Name")
plt.ylabel("Total Sales")   
plt.xticks(rotation=45, ha="right")
plt.tight_layout()  
plt.show()

discount_profit = df.groupby("Profit")["Profit"].sum()
print("\nAverage Profit by discount:")
print(discount_profit)


#Discount Vs Profit Bar
plt.figure(figsize=(10,5))
discount_profit.plot(kind = "bar")

plt.title("Average Profit By  Discount")
plt.xlabel("Discount")
plt.ylabel("Average Profit")

plt.xticks(rotation = 0)
plt.tight_layout()
plt.show()

plt.figure(figsize=(10,6))
plt.scatter(df["Sales"],df["Profit"])

plt.title("Sales Vs Profit Analysis")
plt.xlabel("Sales")
plt.ylabel("Profit")
plt.tight_layout()
plt.show()

#Sales profit summary profit by region
region_summary = df.groupby("Region").agg({
    "Sales": "sum",
    "Profit":"sum",
    "Quantity": "sum"
})

print("\nRegional Sales and Profit Summary:")
print(region_summary)

print("\nStatistically Summary of Sales:")
print(df[["Sales","Profit","Quantity","Discount"]].describe())


import seaborn as sns

plt.figure(figsize=(8,6))
correlation = df[["Sales","Profit","Quantity","Discount"]].corr()
sns.heatmap(correlation,annot = True ,cmap ="coolwarm",fmt = ".2f")
plt.title("Sales data correlation Heatmap")
plt.tight_layout()
plt.show()





