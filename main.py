from sales import add_product, add_sale, view_products, view_sales

add_product("Rice 1kg", 40, 55)
add_product("Sugar 1kg", 35, 45)
add_sale(1, 10, "2026-08-01")
add_sale(2, 5, "2026-08-02")

view_products()
view_sales()

from analytics import best_selling_products, monthly_revenue_trend, profit_margins, plot_top_products

best_selling_products()
monthly_revenue_trend()
profit_margins()
plot_top_products() 

# main.py
from sales import add_product, add_sale, view_products, view_sales
from analytics import (
    best_selling_products,
    peak_sales_days,
    monthly_revenue_trend,
    profit_margins,
    plot_top_products,
    plot_monthly_revenue,
)


def menu():
    print("""
========= SALES DATA ANALYZER =========
1. Add Product
2. Add Sale
3. View Products
4. View Sales
5. Best-Selling Products
6. Peak Sales Days
7. Monthly Revenue Trend
8. Profit Margins
9. Plot: Top Products Chart
10. Plot: Monthly Revenue Chart
0. Exit
=========================================
""")


def main():
    while True:
        menu()
        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Product name: ")
            cost = float(input("Cost price: "))
            sell = float(input("Selling price: "))
            add_product(name, cost, sell)

        elif choice == "2":
            product_id = int(input("Product ID: "))
            qty = int(input("Quantity sold: "))
            date = input("Sale date (YYYY-MM-DD): ")
            add_sale(product_id, qty, date)

        elif choice == "3":
            view_products()

        elif choice == "4":
            view_sales()

        elif choice == "5":
            best_selling_products()

        elif choice == "6":
            peak_sales_days()

        elif choice == "7":
            monthly_revenue_trend()

        elif choice == "8":
            profit_margins()

        elif choice == "9":
            plot_top_products()

        elif choice == "10":
            plot_monthly_revenue()

        elif choice == "0":
            print("Exiting... Goodbye!")
            break

        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()