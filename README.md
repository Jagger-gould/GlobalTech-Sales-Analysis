# GlobalTech-Sales-Analysis
In this module, we shift from programming basics to applying Python skills to business data analysis using Pandas, a powerful library built for working with structured, tabular data.


This project uses **Python**, **Pandas**, and **NumPy** to analyze quarterly sales data for a fictional company called **GlobalTech**. The script loads sales data from a CSV-formatted string, explores the dataset, performs calculations, and prints a business report with insights and recommendations.

---

## Project Overview

The program analyzes GlobalTech's Q1 2024 sales data across multiple regions, stores, product categories, and promotions. It focuses on:

- Loading and previewing the dataset
- Reviewing data structure and summary statistics
- Filtering sales records
- Grouping and analyzing sales by product, category, and region
- Comparing promoted vs non-promoted sales
- Identifying missing data
- Generating business insights and recommendations

---

## Tools and Libraries Used

- **Python**
- **Pandas**
- **NumPy**
- **StringIO** from the `io` module

---

## Dataset Details

The dataset includes the following columns:

- `Date`
- `Region`
- `Store`
- `Category`
- `Product`
- `Units`
- `Unit_Price`
- `Total_Sales`
- `Promotion`

The data covers sales in:

- North America
- Europe
- Asia
- Latin America

It also includes several product categories such as:

- Smartphones
- Computers
- Audio
- Wearables
- Accessories

---

## Features of the Program

### 1. Data Loading
The script reads CSV data stored as a multiline string and converts it into a Pandas DataFrame.

### 2. Data Exploration
The program displays:

- The first 5 rows
- DataFrame info
- Dataset dimensions
- Summary statistics
- Selected columns for review

### 3. Sales Calculations
The script calculates:

- Total units sold
- Total revenue
- Average unit price
- Average sale value

### 4. Filtering Data
The program creates filtered views for:

- North America sales
- High-volume sales
- PhoneX sales with promotion
- February sales

### 5. Grouped Analysis
The script performs grouped analysis to find:

- Total sales by product
- Best-selling product by revenue
- Sales by region
- Average units sold by category
- Average price by category

### 6. Promotion Analysis
The script compares promoted and non-promoted items by:

- Average sale amount
- Total revenue generated

### 7. Data Quality Check
The program identifies:

- Missing values by column
- Percentage of missing data
- Total missing entries

### 8. Business Insights
The script generates:

- Top category by region
- Product revenue contribution
- Recommendations for business improvement

---

## Business Recommendations Generated

Based on the analysis, the program suggests:

1. Increase focus on smartphones, especially **PhoneX**, because it generated the highest total revenue.
2. Strengthen sales strategies in **North America** and **Europe**, since they are the top-performing regions.
3. Fix missing values in **Units** and **Unit_Price** to improve the accuracy of pricing and inventory decisions.

---

## How to Run the Program

1. Make sure Python is installed on your computer.
2. Install the required libraries if needed:

```bash
pip install pandas numpy
