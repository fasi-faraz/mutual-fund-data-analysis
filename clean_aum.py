import pandas as pd
from pathlib import Path

# Step 1: Define file paths
raw_file = Path("data/raw/03_aum_by_fund_house.csv")
processed_folder = Path("data/processed")

# Step 2: Read the original dataset
df = pd.read_csv(raw_file)

print("Original dataset shape:", df.shape)

# Step 3: Remove unnecessary spaces from text columns
df["fund_house"] = df["fund_house"].str.strip()

# Step 4: Convert date column into datetime format
df["date"] = pd.to_datetime(df["date"], errors="coerce")

print("\nDate data type:", df["date"].dtype)
print("Invalid dates:", df["date"].isnull().sum())

# Step 5: Check AUM consistency
expected_aum = df["aum_lakh_crore"] * 100000

print(
    "\nAUM conversion mismatches:",
    (expected_aum.round() != df["aum_crore"]).sum()
)

# Step 6: Validate AUM and number of schemes
print("\nInvalid AUM values:", (df["aum_crore"] < 0).sum())
print("Invalid scheme counts:", (df["num_schemes"] <= 0).sum())

# Step 7: Check duplicate records
print("\nDuplicate rows:", df.duplicated().sum())

# Step 8: Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Step 9: Sort records by date and fund house
df = df.sort_values(by=["date", "fund_house"])

# Step 10: Save cleaned dataset
output_file = processed_folder / "clean_aum_by_fund_house.csv"

df.to_csv(output_file, index=False)

print("\nCleaned AUM data saved successfully!")
print("Output file:", output_file)
print("Final dataset shape:", df.shape)