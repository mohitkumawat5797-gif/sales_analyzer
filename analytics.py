# analytics.py
import pandas as pd
import matplotlib.pyplot as plt
from database import get_connection


def get_sales_dataframe():
    """Fetches joined sales+product data into a Pandas DataFrame."""
    connection = get_connection()
    if connection is None:
        return None

    query = """
        SELECT sales.id, products.name, products.cost_price, products.selling_price,
               sales.quantity, sales.sale_date
        FROM sales
        JOIN products ON sales.product_id = products.id
    """
    df = pd.read_sql(query, connection)
    connection.close()

    # calculated columns
    df["revenue"] = df["quantity"] * df["selling_price"]
    df["profit"] = df["quantity"] * (df["selling_price"] - df["cost_price"])
    df["sale_date"] = pd.to_datetime(df["sale_date"])

    return df


def best_selling_products():
    """Shows products ranked by total quantity sold."""
    df = get_sales_dataframe()
    result = df.groupby("name")["quantity"].sum().sort_values(ascending=False)
    print("\n--- Best-Selling Products (by quantity) ---")
    print(result)
    return result


def peak_sales_days():
    """Shows which dates had the highest revenue."""
    df = get_sales_dataframe()
    result = df.groupby("sale_date")["revenue"].sum().sort_values(ascending=False)
    print("\n--- Peak Sales Days (by revenue) ---")
    print(result.head())
    return result


def monthly_revenue_trend():
    """Shows total revenue grouped by month."""
    df = get_sales_dataframe()
    df["month"] = df["sale_date"].dt.to_period("M")
    result = df.groupby("month")["revenue"].sum()
    print("\n--- Monthly Revenue Trend ---")
    print(result)
    return result


def profit_margins():
    """Shows total profit per product."""
    df = get_sales_dataframe()
    result = df.groupby("name")["profit"].sum().sort_values(ascending=False)
    print("\n--- Profit by Product ---")
    print(result)
    return result


def plot_top_products():
    """Bar chart of best-selling products."""
    result = best_selling_products()
    result.plot(kind="bar", color="skyblue")
    plt.title("Best-Selling Products")
    plt.xlabel("Product")
    plt.ylabel("Quantity Sold")
    plt.tight_layout()
    plt.show()


def plot_monthly_revenue():
    """Line chart of monthly revenue trend."""
    result = monthly_revenue_trend()
    result.plot(kind="line", marker="o", color="green")
    plt.title("Monthly Revenue Trend")
    plt.xlabel("Month")
    plt.ylabel("Revenue")
    plt.tight_layout()
    plt.show()