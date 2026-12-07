# Task 1: Create a New SQLite Database
import sqlite3
try: 
    with sqlite3.connect('../db/magazines.db') as conn:
        conn.execute("PRAGMA foreign_keys = ON")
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


    conn.close()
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


