import sqlite3

# connect to database
conn = sqlite3.connect("database.db")

cursor = conn.cursor()

# create users table (only if not exists)
cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
email TEXT,
password TEXT
)
""")

# create items table (only if not exists)
cursor.execute("""
CREATE TABLE IF NOT EXISTS items(
id INTEGER PRIMARY KEY AUTOINCREMENT,
title TEXT,
description TEXT,
category TEXT,
location TEXT,
status TEXT,
date TEXT,
image TEXT
)
""")

# 🔥 ADD THIS LINE (IMPORTANT)
try:
    cursor.execute("ALTER TABLE items ADD COLUMN user_email TEXT")
    print("Column added successfully")
except:
    print("Column already exists")

conn.commit()
conn.close()

print("Database Ready")