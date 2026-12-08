# Task 1: Create a New SQLite Database
import sqlite3
# Task 3: Populate Tables with Data
def add_publisher(cursor,name):
    try: 
        cursor.execute("INSERT INTO publishers (name) VALUES (?)", (name,))
    except sqlite3.IntegrityError:
        print(f"{name}, is already in the database")

def add_magazine(cursor, name, publisher_name):
        cursor.execute("SELECT id FROM publishers WHERE name =?", (publisher_name,))
        result= cursor.fetchone()
        if result is None:
            print(f"There is no publisher named {publisher_name}.")
            return
        publisher_id = result[0]
        try:
            cursor.execute("INSERT INTO magazines (name, publisher_id) VALUES (?, ?)",(name, publisher_id))
        except sqlite3.IntegrityError:
            print(f"{name} is already in the database.")

def add_subscriber(cursor, name, address):
    cursor.execute("SELECT id FROM subscribers WHERE name = ? AND address = ?",(name, address))
    if cursor.fetchone() is not None:
        print(f"{name} at {address} is already in the database.")
        return
    cursor.execute("INSERT INTO subscribers (name, address) VALUES (?, ?)",(name, address))

def add_subscription(cursor, subscriber_name, subscriber_address, magazine_name, expiration_date):
    cursor.execute(
        "SELECT id FROM subscribers WHERE name = ? AND address = ?",
        (subscriber_name, subscriber_address))
    result = cursor.fetchone()
    if result is None:
        print(f"There is no subscriber named {subscriber_name} at {subscriber_address}.")
        return
    subscriber_id = result[0]

    cursor.execute("SELECT id FROM magazines WHERE name = ?", (magazine_name,))
    result = cursor.fetchone()
    if result is None:
        print(f"There is no magazine named {magazine_name}.")
        return
    magazine_id = result[0]

    cursor.execute("SELECT id FROM subscriptions WHERE subscriber_id = ? AND magazine_id = ?",(subscriber_id, magazine_id))
    if cursor.fetchone() is not None:
        print(f"{subscriber_name} is already subscribed to {magazine_name}.")
        return

    try:
        cursor.execute("INSERT INTO subscriptions (subscriber_id, magazine_id, expiration_date) VALUES (?, ?, ?)",(subscriber_id, magazine_id, expiration_date))
    except sqlite3.Error as e:
        print(f"Error adding subscription: {e}")

try: 
    with sqlite3.connect('../db/magazines.db') as conn:
        conn.execute("PRAGMA foreign_keys = 1")
        cursor = conn.cursor()
#Task 2:
        cursor.execute('''CREATE TABLE IF NOT EXISTS publishers (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL UNIQUE
        )''')

        cursor.execute('''CREATE TABLE IF NOT EXISTS magazines (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL UNIQUE,
            publisher_id INTEGER NOT NULL,
            FOREIGN KEY (publisher_id) REFERENCES publishers(id)
        )''')

        cursor.execute('''CREATE TABLE IF NOT EXISTS subscribers (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            address TEXT NOT NULL
        )''')

        cursor.execute('''CREATE TABLE IF NOT EXISTS subscriptions (
            id INTEGER PRIMARY KEY,
            subscriber_id INTEGER NOT NULL,
            magazine_id INTEGER NOT NULL,
            expiration_date TEXT NOT NULL,
            FOREIGN KEY (subscriber_id) REFERENCES subscribers(id),
            FOREIGN KEY (magazine_id) REFERENCES magazines(id)
        )''')

        add_publisher(cursor, "Condé Nast")
        add_publisher(cursor, "Hearst")
        add_publisher(cursor, "Time Inc")

        add_magazine(cursor, "Vogue", "Condé Nast")
        add_magazine(cursor, "Elle", "Hearst")
        add_magazine(cursor, "Time", "Time Inc")

        add_subscriber(cursor, "Maria Lopez", "12 Main St")
        add_subscriber(cursor, "John Smith", "45 Oak Ave")
        add_subscriber(cursor, "Ana Perez", "9 Pine Rd")

        add_subscription(cursor, "Maria Lopez", "12 Main St", "Vogue", "2027-01-01")
        add_subscription(cursor, "John Smith", "45 Oak Ave", "Elle", "2027-06-30")
        add_subscription(cursor, "Ana Perez", "9 Pine Rd", "Time", "2027-03-15")

        # Task 4: Write SQL Queries

        cursor.execute("SELECT * FROM subscribers")
        for row in cursor.fetchall():
            print(row)

        cursor.execute("SELECT * FROM magazines ORDER BY name")
        for row in cursor.fetchall():
            print(row)

        cursor.execute('''
            SELECT magazines.name, publishers.name
            FROM magazines
            JOIN publishers ON magazines.publisher_id = publishers.id
            WHERE publishers.name = ?
        ''', ("Hearst",))
        for row in cursor.fetchall():
            print(row)

        conn.commit()
except sqlite3.Error as e:
    print(f"Error: {e}")

# Task 2: Define Database Structure
#1. publisher - unique name, magazine unique name
# subscribers - each has a name and address 
# one-to-many relationship between publisher and magazine
#many-to-many relationship between magazines and subscribers, a
# magazine can have many subcribers. 
# Have a join table called subscriptions, also stores expiration date(string)
# all names, address, and expiration musta be non-null.
# The pubisher table will have a foreign key to the magazine table.    
# The subscriptions table will have foreign keys to both the magazine and subscriber tables.

