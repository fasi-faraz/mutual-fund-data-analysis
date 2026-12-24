
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "bluestock_mf.db"

# Connect to the database
connection = sqlite3.connect(DB_PATH)

# Check row counts
tables = [
    "dim_fund",
    "dim_date",
    "fact_nav",
    "fact_transactions",
    "fact_performance",
    "fact_aum"
]

print("DATABASE ROW COUNT VERIFICATION")
print("-" * 40)

for table in tables:
    result = connection.execute(
        f"SELECT COUNT(*) FROM {table}"
    ).fetchone()

    print(f"{table}: {result[0]} rows")

# Check foreign key relationships
errors = connection.execute(
    "PRAGMA foreign_key_check"
).fetchall()

print("\nFOREIGN KEY VALIDATION")

if errors:
    print("Foreign key errors found:")
    print(errors)
else:
    print("No foreign key errors found!")

connection.close()
