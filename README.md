# E-Commerce Sales Analysis

## Project Overview

This project performs Exploratory Data Analysis (EDA) on an e-commerce sales dataset using Python.

The objective is to analyze sales, profit, products, categories, regions, payment methods, monthly trends, and discounts to identify useful business insights.

## Tools & Technologies

- Python
- Pandas
- Matplotlib
- VS Code
- CSV Dataset

## Project Structure

E-Commerce-Sales-Analysis/
│
├── data/
│   └── ecommerce_sales_data.csv
│
├── notebooks/
│   └── sales_analysis.py
│
├── visualizations/
│
├── test.py
│
└── README.md

## Data Cleaning

The original dataset contained:

- 1002 rows
- 13 columns
- 3 missing Discount values
- 2 missing City values
- 2 duplicate rows

After data cleaning:

- 1000 rows
- 13 columns
- Missing values handled
- Duplicate rows removed
- Order_Date converted to datetime format

## Overall Business Performance

- Total Sales: ₹4.26 Crore
- Total Profit: ₹65.39 Lakh
- Average Sales per Order: ₹42,636.69
- Average Profit per Order: ₹6,539.17
- Total Quantity Sold: 2,976

## Analysis Performed

- Sales by Category
- Profit by Category
- Sales by Region
- Profit by Region
- Sales by Product
- Sales by Payment Mode
- Top 10 Products by Sales
- Top 5 Products by Profit
- Monthly Sales Trend
- Monthly Profit Trend
- Discount vs Profit Analysis

## Key Business Insights

### Category Performance

Electronics generated the highest sales and profit among all categories.

### Product Performance

Laptop generated the highest sales, while Headphones generated the highest profit among the top products.

### Regional Performance

The West region generated the highest sales and profit.

### Payment Mode

UPI generated the highest total sales among the payment methods.

### Monthly Performance

July 2025 recorded the highest monthly profit, while September 2025 recorded the lowest monthly profit.

### Discount Analysis

Orders with 0% discount had the highest average profit in this dataset.

## Conclusion

The analysis provides useful insights into e-commerce business performance.

Electronics is the strongest category, while the West region is the strongest region. UPI is the leading payment mode, and products such as Laptop and Headphones contribute significantly to business performance.

The analysis also indicates that discount strategies should be carefully evaluated because higher discounts do not automatically increase profitability.

## Future Improvements

- Create an interactive Power BI dashboard
- Perform sales forecasting
- Analyze customer purchasing behavior
- Perform customer segmentation
- Add interactive KPIs and filters
- Use advanced statistical analysis

## Author

Data Analytics Project