
import sqlite3

# Create a sample database
connection = sqlite3.connect("database/sample.db")

cursor = connection.cursor()

# Create customers table
cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    customer_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT,
    city TEXT
)
""")

# Create orders table
cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    product TEXT,
    amount REAL,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
)
""")

# Insert sample customers
cursor.executemany("""
INSERT INTO customers (customer_id, name, email, city)
VALUES (?, ?, ?, ?)
""", [
    (1, "Rahul", "rahul@gmail.com", "Hyderabad"),
    (2, "Priya", "priya@gmail.com", "Bangalore"),
    (3, "Arjun", "arjun@gmail.com", "Chennai")
])

# Insert sample orders
cursor.executemany("""
INSERT INTO orders (order_id, customer_id, product, amount)
VALUES (?, ?, ?, ?)
""", [
    (101, 1, "Laptop", 55000),
    (102, 2, "Mobile", 25000),
    (103, 1, "Keyboard", 2000),
    (104, 3, "Monitor", 15000)
])

connection.commit()
connection.close()

print("Sample database created successfully!")
