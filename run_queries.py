
import sqlite3
from pathlib import Path
import pandas as pd

# Locate the database
BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "bluestock_mf.db"

# Connect to SQLite
connection = sqlite3.connect(DB_PATH)

# Read SQL query from queries.sql
QUERY_PATH = BASE_DIR / "sql" / "queries.sql"

with open(QUERY_PATH, "r", encoding="utf-8") as file:
   sql_query = file.read().split(";")[9]

# Execute query and display results
result = pd.read_sql_query(sql_query, connection)

print("QUERY 10: AVERAGE TRANSACTION AMOUNT BY TYPE")
print(result.to_string(index=False))

connection.close()


