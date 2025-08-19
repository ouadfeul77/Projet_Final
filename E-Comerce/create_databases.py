import os
import sqlite3

BASE_DIR = r"D:\Projet_Final\E-Comerce"
PRODUCT_DB = os.path.join(BASE_DIR, "products.db")
USER_DB = os.path.join(BASE_DIR, "users.db")

# Remove old files
for db_file in [PRODUCT_DB, USER_DB]:
    if os.path.exists(db_file):
        os.remove(db_file)
        print(f"Deleted old file: {db_file}")

# Create products.db
conn = sqlite3.connect(PRODUCT_DB)
cur = conn.cursor()
cur.execute('''
CREATE TABLE products(
    id INTEGER PRIMARY KEY,
    name TEXT,
    price REAL,
    description TEXT
)
''')
cur.execute("INSERT INTO products (name, price, description) VALUES ('Laptop', 999.99, 'High-end laptop')")
cur.execute("INSERT INTO products (name, price, description) VALUES ('Phone', 499.99, 'Latest smartphone')")
cur.execute("INSERT INTO products (name, price, description) VALUES ('Headphones', 149.99, 'Noise-cancelling headphones')")
conn.commit()
conn.close()
print("Created products.db with sample products.")

# Create users.db
conn = sqlite3.connect(USER_DB)
cur = conn.cursor()
cur.execute('''
CREATE TABLE users(
    id INTEGER PRIMARY KEY,
    username TEXT UNIQUE,
    password TEXT
)
''')
conn.commit()
conn.close()
print("Created users.db with empty users table.")
