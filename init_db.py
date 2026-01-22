import sqlite3

# Connect to the database (creates database.db if it doesn't exist)
conn = sqlite3.connect("database.db")
cur = conn.cursor()

# Create the contacts table if it doesn't exist
cur.execute("""
CREATE TABLE IF NOT EXISTS contacts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL,
    message TEXT NOT NULL
)
""")

conn.commit()
conn.close()

print("Table 'contacts' created successfully!")
