import sqlite3
# Task 1: Complex JOINs with Aggregation

conn = sqlite3.connect("./db/lesson.db")
conn.execute("PRAGMA foreign_keys = 1")
cursor = conn.cursor()

query = """
SELECT o.order_id,
       SUM(p.price * li.quantity) AS total_price
FROM orders AS o
JOIN line_items AS li ON o.order_id = li.order_id
JOIN products AS p ON li.product_id = p.product_id
GROUP BY o.order_id
ORDER BY o.order_id
LIMIT 5;
"""
cursor.execute(query)

for order_id, total_price in cursor.fetchall():
    print(f"Order {order_id}: {total_price:.2f}")

# Task 2: Understanding Subqueries
query = """
SELECT c.customer_name,
       AVG(order_totals.total_price) AS average_total_price
FROM customers AS c
LEFT JOIN (
    SELECT o.customer_id AS customer_id_b,
           SUM(p.price * li.quantity) AS total_price
    FROM orders AS o
    JOIN line_items AS li ON o.order_id = li.order_id
    JOIN products AS p ON li.product_id = p.product_id
    GROUP BY o.order_id
) AS order_totals
    ON c.customer_id = order_totals.customer_id_b
GROUP BY c.customer_id;
"""


cursor.execute(query)
print("Task 2:")
for customer_name, average_total_price in cursor.fetchall():
    if average_total_price is None:
        print(f"{customer_name}: no orders")
    else:
        print(f"{customer_name}: {average_total_price:.2f}")

#Task 3: An Insert Transaction Based on Data
print("Task 3:")
cursor.execute(
    "SELECT customer_id FROM customers WHERE customer_name = ?;",("Perez and Sons",),)
customer_id = cursor.fetchone()[0]

cursor.execute(
    "SELECT employee_id FROM employees WHERE first_name = ? AND last_name = ?;",("Miranda", "Harris"),)
employee_id = cursor.fetchone()[0]

cursor.execute("SELECT product_id FROM products ORDER BY price LIMIT 5;")
product_ids = [row[0] for row in cursor.fetchall()]

try:
    cursor.execute("""
        INSERT INTO orders (customer_id, employee_id, date)
        VALUES (?, ?, date('now'))
        RETURNING order_id;""",(customer_id, employee_id),)
    order_id = cursor.fetchone()[0]

    for product_id in product_ids:
        cursor.execute("INSERT INTO line_items (order_id, product_id, quantity) VALUES (?, ?, ?);",
        (order_id, product_id, 10),)

    conn.commit()
except sqlite3.Error as e:
    conn.rollback() 
    print("Transaction failed:", e)
else:
    cursor.execute(
        """
        SELECT li.line_item_id, li.quantity, p.product_name
        FROM line_items AS li
        JOIN products AS p ON li.product_id = p.product_id
        WHERE li.order_id = ?
        ORDER BY li.line_item_id;""",(order_id,),)
    for line_item_id, quantity, product_name in cursor.fetchall():
        print(f"Line item {line_item_id}: {quantity} x {product_name}")

# Task 4: Aggregation with HAVING
print("Task 4:")
query = """
SELECT e.employee_id,
       e.first_name,
       e.last_name,
       COUNT(o.order_id) AS order_count
FROM employees AS e
JOIN orders AS o ON e.employee_id = o.employee_id
GROUP BY e.employee_id
HAVING COUNT(o.order_id) > 5;
"""
cursor.execute(query)
for employee_id, first_name, last_name, order_count in cursor.fetchall():
    print(f"{employee_id}: {first_name} {last_name} - {order_count} orders")
conn.close()