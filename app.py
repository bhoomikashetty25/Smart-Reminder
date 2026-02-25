import sqlite3

# Create database
conn = sqlite3.connect("medicine.db")

conn.execute("""
CREATE TABLE IF NOT EXISTS medicines (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    time TEXT,
    status TEXT
)
""")

print("Database and table created successfully!")

conn.close()