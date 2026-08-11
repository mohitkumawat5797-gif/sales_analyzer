
from database import get_connection

def add_product(name, cost_price, selling_price):
    """Adds a new product to the products table."""
    connection = get_connection()
    if connection is None:
        return

    cursor = connection.cursor()
    query = "INSERT INTO products (name, cost_price, selling_price) VALUES (%s, %s, %s)"
    cursor.execute(query, (name, cost_price, selling_price))
    connection.commit()

    print(f"Product '{name}' added successfully.")
    cursor.close()
    connection.close()


def add_sale(product_id, quantity, sale_date):
    """Records a new sale for an existing product."""
    connection = get_connection()
    if connection is None:
        return

    cursor = connection.cursor()
    query = "INSERT INTO sales (product_id, quantity, sale_date) VALUES (%s, %s, %s)"
    cursor.execute(query, (product_id, quantity, sale_date))
    connection.commit()

    print("Sale recorded successfully.")
    cursor.close()
    connection.close()


def view_products():
    """Displays all products."""
    connection = get_connection()
    if connection is None:
        return

    cursor = connection.cursor()
    cursor.execute("SELECT id, name, cost_price, selling_price FROM products")
    rows = cursor.fetchall()

    print("\n--- Products ---")
    for row in rows:
        print(f"ID: {row[0]} | {row[1]} | Cost: {row[2]} | Sell: {row[3]}")

    cursor.close()
    connection.close()


def view_sales():
    """Displays all sales with product names joined in."""
    connection = get_connection()
    if connection is None:
        return

    cursor = connection.cursor()
    query = """
        SELECT sales.id, products.name, sales.quantity, sales.sale_date
        FROM sales
        JOIN products ON sales.product_id = products.id
        ORDER BY sales.sale_date
    """
    cursor.execute(query)
    rows = cursor.fetchall()

    print("\n--- Sales ---")
    for row in rows:
        print(f"Sale ID: {row[0]} | Product: {row[1]} | Qty: {row[2]} | Date: {row[3]}")

    cursor.close()
    connection.close()