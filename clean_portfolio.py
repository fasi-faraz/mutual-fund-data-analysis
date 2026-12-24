import pandas as pd
from pathlib import Path

# Step 1: Define file paths
raw_file = Path("data/raw/09_portfolio_holdings.csv")
processed_folder = Path("data/processed")

# Step 2: Read the original dataset
df = pd.read_csv(raw_file)

print("Original dataset shape:", df.shape)

# Step 3: Remove unnecessary spaces from text columns
text_columns = [
    "stock_symbol",
    "stock_name",
    "sector"
]

for column in text_columns:
    df[column] = df[column].str.strip()

# Step 4: Convert portfolio_date into datetime format
df["portfolio_date"] = pd.to_datetime(
    df["portfolio_date"],
    errors="coerce"
)

print("\nPortfolio date data type:", df["portfolio_date"].dtype)
print("Invalid portfolio dates:", df["portfolio_date"].isnull().sum())

# Step 5: Validate AMFI codes
print("\nInvalid AMFI codes:", (df["amfi_code"] <= 0).sum())

# Step 6: Validate portfolio weights
print("\nNegative portfolio weights:", (df["weight_pct"] < 0).sum())
print("Weights above 100%:", (df["weight_pct"] > 100).sum())

# Step 7: Validate financial values
print("\nInvalid market values:", (df["market_value_cr"] < 0).sum())
print("Invalid stock prices:", (df["current_price_inr"] <= 0).sum())

# Step 8: Check duplicate holdings
print("\nDuplicate rows:", df.duplicated().sum())

print(
    "Duplicate fund-stock-date combinations:",
    df.duplicated(
        subset=["amfi_code", "stock_symbol", "portfolio_date"]
    ).sum()
)

# Step 9: Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Step 10: Sort records
df = df.sort_values(
    by=["amfi_code", "portfolio_date", "stock_symbol"]
)

# Step 11: Save cleaned dataset
output_file = processed_folder / "clean_portfolio_holdings.csv"

df.to_csv(output_file, index=False)

print("\nCleaned Portfolio Holdings data saved successfully!")
print("Output file:", output_file)
print("Final dataset shape:", df.shape)