# Sales Data Analyzer

A CLI-based retail analytics tool built with Python and MySQL to track sales 
for a small shop and generate business insights.

## Features
- Add/view products and sales (CRUD)
- Best-selling products by quantity
- Peak sales days by revenue
- Monthly revenue trend
- Profit margin analysis per product
- Visualizations (bar chart, line chart) using Matplotlib

## Tech Stack
Python, MySQL, mysql-connector-python, Pandas, Matplotlib

## Setup
1. Create MySQL database using schema in `database.sql`
2. Update credentials in `database.py`
3. `pip install -r requirements.txt`
4. `python main.py`

## Sample Insights
- Identifies top 3 best-selling products
- Shows month-over-month revenue growth
- Flags which products have the highest profit margin (not just highest sales)