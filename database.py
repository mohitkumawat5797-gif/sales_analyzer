

import mysql.connector
from mysql.connector import Error

def get_connection():
    """Creates and returns a connection to the MySQL database."""
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",          
            password="password@123",  
            database="sales_analyzer"
        )
        return connection
    except Error as e:
        print(f"Error connecting to database: {e}")
        return None