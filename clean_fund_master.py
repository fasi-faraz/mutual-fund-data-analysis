import pandas as pd
from pathlib import Path

# Step 1: Define file paths
raw_file = Path("data/raw/01_fund_master.csv")
processed_folder = Path("data/processed")

# Step 2: Read the original dataset
df = pd.read_csv(raw_file)

print("Original dataset shape:", df.shape)

# Step 3: Remove unnecessary spaces from text columns
text_columns = df.select_dtypes(include="str").columns

for column in text_columns:
    df[column] = df[column].str.strip()

# Step 4: Convert launch_date into datetime format
df["launch_date"] = pd.to_datetime(
    df["launch_date"],
    errors="coerce"
)

print("\nLaunch date data type:")
print(df["launch_date"].dtype)

print("\nInvalid launch dates:", df["launch_date"].isnull().sum())

# Step 5: Check AMFI code uniqueness
print("\nDuplicate AMFI codes:", df["amfi_code"].duplicated().sum())

# Step 6: Validate numeric columns
print("\nInvalid expense ratios:", (df["expense_ratio_pct"] < 0).sum())

print(
    "\nInvalid minimum SIP amounts:",
    (df["min_sip_amount"] <= 0).sum()
)

print(
    "\nInvalid minimum lumpsum amounts:",
    (df["min_lumpsum_amount"] <= 0).sum()
)

# Step 7: Check missing values and duplicate rows
print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate rows:", df.duplicated().sum())

# Step 8: Save cleaned dataset
output_file = processed_folder / "clean_fund_master.csv"

df.to_csv(output_file, index=False)

print("\nCleaned Fund Master data saved successfully!")
print("Output file:", output_file)
print("Final dataset shape:", df.shape)