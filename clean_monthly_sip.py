import pandas as pd
from pathlib import Path

# Step 1: Define file paths
raw_file = Path("data/raw/04_monthly_sip_inflows.csv")
processed_folder = Path("data/processed")

# Step 2: Read the original dataset
df = pd.read_csv(raw_file)

print("Original dataset shape:", df.shape)

# Step 3: Convert month into datetime format
df["month"] = pd.to_datetime(
    df["month"],
    format="%Y-%m",
    errors="coerce"
)

print("\nMonth data type:", df["month"].dtype)
print("Invalid months:", df["month"].isnull().sum())

# Step 4: Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Step 5: Check expected missing YoY values
print(
    "\nMissing YoY growth values:",
    df["yoy_growth_pct"].isnull().sum()
)

# Step 6: Validate numeric values
numeric_columns = [
    "sip_inflow_crore",
    "active_sip_accounts_crore",
    "new_sip_accounts_lakh",
    "sip_aum_lakh_crore"
]

for column in numeric_columns:
    print(
        f"Invalid negative values in {column}:",
        (df[column] < 0).sum()
    )

# Step 7: Check duplicate months
print(
    "\nDuplicate months:",
    df["month"].duplicated().sum()
)

# Step 8: Check duplicate rows
print("\nDuplicate rows:", df.duplicated().sum())

# Step 9: Sort by month
df = df.sort_values(by="month")

# Step 10: Save cleaned dataset
output_file = processed_folder / "clean_monthly_sip_inflows.csv"

df.to_csv(output_file, index=False)

print("\nCleaned Monthly SIP data saved successfully!")
print("Output file:", output_file)
print("Final dataset shape:", df.shape)