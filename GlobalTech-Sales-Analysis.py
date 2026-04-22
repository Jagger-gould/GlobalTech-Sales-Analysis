# Module 9 Assignment: Introduction to Data Analysis with Pandas
# GlobalTech Sales Analysis

import pandas as pd
import numpy as np
from io import StringIO

# Title
print("=" * 60)
print("GLOBALTECH QUARTERLY SALES ANALYSIS")
print("=" * 60)

# Create dataset
csv_content = """Date,Region,Store,Category,Product,Units,Unit_Price,Total_Sales,Promotion
2024-01-15,North America,NA001,Smartphones,PhoneX,12,899.99,10799.88,No
2024-01-18,Europe,EU002,Computers,LaptopPro,8,1299.99,10399.92,Yes
2024-01-20,Asia,AS001,Audio,WirelessEarbuds,25,149.99,3749.75,No
2024-01-22,North America,NA002,Wearables,SmartWatch,15,249.99,3749.85,No
2024-01-25,Latin America,LA001,Smartphones,PhoneX,7,899.99,6299.93,Yes
2024-01-27,Europe,EU001,Accessories,PhoneCase,35,24.99,874.65,No
2024-01-30,Asia,AS002,Smartphones,PhoneSE,18,499.99,8999.82,No
2024-02-02,North America,NA001,Computers,LaptopPro,6,1299.99,7799.94,No
2024-02-05,Europe,EU002,Wearables,SmartWatch,20,249.99,4999.80,Yes
2024-02-08,North America,NA003,Audio,WirelessEarbuds,30,149.99,4499.70,Yes
2024-02-10,Asia,AS001,Accessories,ChargingCable,45,19.99,899.55,No
2024-02-12,Latin America,LA001,Computers,TabletBasic,12,399.99,4799.88,No
2024-02-15,North America,NA002,Smartphones,PhoneSE,14,499.99,6999.86,No
2024-02-18,Europe,EU001,Audio,BlueSpeaker,22,79.99,1759.78,Yes
2024-02-20,Asia,AS002,Wearables,FitnessTracker,28,129.99,3639.72,No
2024-02-22,North America,NA001,Accessories,PhoneCase,50,24.99,1249.50,Yes
2024-02-25,Latin America,LA002,Smartphones,PhoneX,9,,8099.91,No
2024-02-28,Europe,EU002,Computers,LaptopBasic,10,899.99,8999.90,No
2024-03-02,North America,NA003,Wearables,FitnessTracker,,129.99,2599.80,Yes
2024-03-05,Asia,AS001,Smartphones,PhoneSE,15,499.99,7499.85,No
2024-03-08,Europe,EU001,Accessories,ChargingCable,60,19.99,1199.40,Yes
2024-03-10,North America,NA002,Computers,TabletPro,7,599.99,4199.93,No
2024-03-12,Latin America,LA001,Audio,WirelessEarbuds,18,149.99,2699.82,No
2024-03-15,North America,NA001,Wearables,SmartWatch,12,249.99,2999.88,No
2024-03-18,Europe,EU002,Smartphones,PhoneX,11,899.99,9899.89,Yes
2024-03-20,Asia,AS002,Computers,LaptopPro,6,1299.99,7799.94,No
2024-03-22,North America,NA001,Audio,BlueSpeaker,25,79.99,1999.75,No
2024-03-25,Latin America,LA002,Accessories,PhoneCase,40,,999.60,No
"""

sales_data_csv = StringIO(csv_content)

# Load data
sales_df = pd.read_csv(sales_data_csv)

# Preview data
print("\nFirst 5 rows:")
print(sales_df.head())

# Basic info
print("\nDataFrame Info:")
sales_df.info()

# Shape
print("\nDimensions of DataFrame:")
print(sales_df.shape)

# Summary
print("\nSummary Statistics:")
print(sales_df.describe())

# Show selected columns
print("\nSelected Columns (Product, Units, Total_Sales):")
print(sales_df[["Product", "Units", "Total_Sales"]])

# Totals
total_units = sales_df["Units"].sum()
total_revenue = sales_df["Total_Sales"].sum()
avg_unit_price = sales_df["Unit_Price"].mean()

# Filters
na_sales = sales_df[sales_df["Region"] == "North America"]
high_volume_sales = sales_df[sales_df["Units"] > 20]
phonex_promo = sales_df[(sales_df["Product"] == "PhoneX") & (sales_df["Promotion"] == "Yes")]
feb_sales = sales_df[sales_df["Date"].str.contains("2024-02")]

# Product and region analysis
product_sales = sales_df.groupby("Product")["Total_Sales"].sum()
best_product = product_sales.idxmax()

sales_by_region = sales_df.groupby("Region")["Total_Sales"].sum().sort_values(ascending=False)
avg_units_by_category = sales_df.groupby("Category")["Units"].mean()

# Promotion analysis
promo_sales = sales_df[sales_df["Promotion"] == "Yes"]
no_promo_sales = sales_df[sales_df["Promotion"] == "No"]

promo_comparison = {
    "promo_avg_sales": promo_sales["Total_Sales"].mean(),
    "no_promo_avg_sales": no_promo_sales["Total_Sales"].mean(),
    "promo_total_revenue": promo_sales["Total_Sales"].sum(),
    "no_promo_total_revenue": no_promo_sales["Total_Sales"].sum()
}

# Missing data
missing_counts = sales_df.isna().sum()
missing_percentages = (sales_df.isna().sum() / len(sales_df)) * 100

# Top category in each region
region_category_sales = sales_df.groupby(["Region", "Category"])["Total_Sales"].sum()
top_categories_by_region = region_category_sales.groupby(level=0).idxmax().apply(lambda x: x[1])

# Average price by category
avg_price_by_category = sales_df.groupby("Category")["Unit_Price"].mean()

# Product revenue analysis
product_revenue_analysis = sales_df.groupby("Product")["Total_Sales"].sum().to_frame(name="total_revenue")
product_revenue_analysis["percentage"] = (product_revenue_analysis["total_revenue"] / total_revenue) * 100

# Report title
print("\n" + "=" * 60)
print("GLOBALTECH Q1 2024 SALES ANALYSIS REPORT")
print("=" * 60)

# Overall performance
average_sale_value = total_revenue / len(sales_df)

print("\nOverall Performance:")
print(f"- Total Revenue: ${total_revenue:,.2f}")
print(f"- Total Units Sold: {total_units:.0f}")
print(f"- Average Sale Value: ${average_sale_value:,.2f}")

# Regional performance
print("\nRegional Performance:")
for region, sales in sales_by_region.items():
    print(f"{region}: ${sales:,.2f}")

# Category performance
print("\nCategory Performance:")
for category in avg_units_by_category.index:
    print(f"{category}: Avg Units: {avg_units_by_category[category]:.1f}, Avg Price: ${avg_price_by_category[category]:.2f}")

# Promotion effectiveness
print("\nPromotion Effectiveness:")
print(f"- Promoted Items Avg Sale: ${promo_comparison['promo_avg_sales']:,.2f}")
print(f"- Non-Promoted Items Avg Sale: ${promo_comparison['no_promo_avg_sales']:,.2f}")
print(f"- Revenue from Promotions: ${promo_comparison['promo_total_revenue']:,.2f}")

# Data quality
missing_columns = missing_counts[missing_counts > 0].index.tolist()
total_missing_entries = missing_counts.sum()

print("\nData Quality Report:")
print(f"- Missing Values Found: {missing_columns}")
print(f"- Total Missing Entries: {total_missing_entries}")

# Recommendations
print("\nKEY BUSINESS RECOMMENDATIONS:")
print("1. Increase focus on smartphones, especially PhoneX, since it generated the highest total revenue.")
print("2. Strengthen sales strategies in North America and Europe, which are the top-performing regions by total sales.")
print("3. Address missing values in Units and Unit_Price immediately because incomplete data can reduce accuracy in pricing and inventory decisions.")

# Extra business insight
print("\nTop Category by Region:")
for region, category in top_categories_by_region.items():
    print(f"- {region}: {category}")

print("\nProduct Revenue Analysis:")
print(product_revenue_analysis.sort_values(by="total_revenue", ascending=False))