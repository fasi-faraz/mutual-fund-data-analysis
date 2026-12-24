
import sqlite3
from pathlib import Path

# Project folder
BASE_DIR = Path(__file__).resolve().parent

# Database and schema file locations
DB_PATH = BASE_DIR / "bluestock_mf.db"
SCHEMA_PATH = BASE_DIR / "sql" / "schema.sql"

# Read SQL commands from schema.sql
with open(SCHEMA_PATH, "r", encoding="utf-8") as file:
    schema = file.read()

# Connect to SQLite database
connection = sqlite3.connect(DB_PATH)

# Enable foreign key checking
connection.execute("PRAGMA foreign_keys = ON")

# Execute all SQL table creation commands
connection.executescript(schema)

# Confirm tables
tables = connection.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type = 'table'
    AND name NOT LIKE 'sqlite_%'
""").fetchall()

print("Database created successfully!")
print("\nTables created:")

for table in tables:
    print("-", table[0])

connection.close()
