
import pandas as pd
from pathlib import Path

# 1. Set project paths
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data" / "processed"

# 2. Read the six cleaned datasets
fund = pd.read_csv(DATA_DIR / "clean_fund_master.csv")
nav = pd.read_csv(DATA_DIR / "clean_nav.csv")
transactions = pd.read_csv(DATA_DIR / "clean_transactions.csv")
performance = pd.read_csv(DATA_DIR / "clean_performance.csv")
aum = pd.read_csv(DATA_DIR / "clean_aum_by_fund_house.csv")

print("All six datasets loaded successfully!")

# 3. Convert date columns into proper datetime format
fund["launch_date"] = pd.to_datetime(fund["launch_date"], errors="coerce")
nav["date"] = pd.to_datetime(nav["date"], errors="coerce")
transactions["transaction_date"] = pd.to_datetime(
    transactions["transaction_date"], errors="coerce"
)
aum["date"] = pd.to_datetime(aum["date"], errors="coerce")

# 4. Combine all dates into one collection
all_dates = pd.concat([
    fund["launch_date"],
    nav["date"],
    transactions["transaction_date"],
    aum["date"]
], ignore_index=True)

# 5. Remove missing dates and duplicates
all_dates = (
    all_dates
    .dropna()
    .drop_duplicates()
    .sort_values()
    .reset_index(drop=True)
)

# 6. Create date IDs in YYYYMMDD format
dim_date = pd.DataFrame()

dim_date["date_id"] = all_dates.dt.strftime("%Y%m%d").astype(int)
dim_date["date"] = all_dates.dt.strftime("%Y-%m-%d")
dim_date["year"] = all_dates.dt.year
dim_date["month"] = all_dates.dt.month
dim_date["day"] = all_dates.dt.day
dim_date["month_name"] = all_dates.dt.strftime("%B")
dim_date["quarter"] = all_dates.dt.quarter

# 7. Display date dimension summary
print("\nDate dimension created!")
print("Total unique dates:", len(dim_date))

print("\nFirst 5 rows:")
print(dim_date.head())

print("\nLast 5 rows:")
print(dim_date.tail())



from sqlalchemy import create_engine, event

# 8. Create SQLAlchemy database connection
DB_PATH = BASE_DIR / "bluestock_mf.db"

engine = create_engine(f"sqlite:///{DB_PATH}")

# Enable foreign key checking for every connection
@event.listens_for(engine, "connect")
def enable_foreign_keys(dbapi_connection, connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys = ON")
    cursor.close()

print("\nConnected to SQLite database!")

# 9. Prepare date ID mapping
date_map = dict(zip(dim_date["date"], dim_date["date_id"]))

# Prepare dates in fact datasets
nav["date"] = nav["date"].dt.strftime("%Y-%m-%d")
transactions["transaction_date"] = (
    transactions["transaction_date"].dt.strftime("%Y-%m-%d")
)
aum["date"] = aum["date"].dt.strftime("%Y-%m-%d")

# Replace original dates with date IDs
nav["date_id"] = nav["date"].map(date_map)
transactions["transaction_date_id"] = (
    transactions["transaction_date"].map(date_map)
)
aum["date_id"] = aum["date"].map(date_map)

# 10. Prepare data for database tables
fact_nav = nav[["amfi_code", "date_id", "nav"]]

fact_transactions = transactions[
    [
        "investor_id",
        "transaction_date_id",
        "amfi_code",
        "transaction_type",
        "amount_inr",
        "state",
        "city",
        "city_tier",
        "age_group",
        "gender",
        "annual_income_lakh",
        "payment_mode",
        "kyc_status"
    ]
]

fact_aum = aum[
    ["date_id", "fund_house", "aum_lakh_crore", "aum_crore", "num_schemes"]
]

# 11. Load all six tables in the correct order
with engine.begin() as connection:

    fund.to_sql(
        "dim_fund",
        connection,
        if_exists="append",
        index=False
    )

    dim_date.to_sql(
        "dim_date",
        connection,
        if_exists="append",
        index=False
    )

    fact_nav.to_sql(
        "fact_nav",
        connection,
        if_exists="append",
        index=False
    )

    fact_transactions.to_sql(
        "fact_transactions",
        connection,
        if_exists="append",
        index=False
    )

    performance.to_sql(
        "fact_performance",
        connection,
        if_exists="append",
        index=False
    )

    fact_aum.to_sql(
        "fact_aum",
        connection,
        if_exists="append",
        index=False
    )

print("\nAll six tables loaded successfully!")

engine.dispose()
