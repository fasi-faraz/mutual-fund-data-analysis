import pandas as pd
from pathlib import Path

# Step 1: Define file paths
raw_file = Path("data/raw/06_industry_folio_count.csv")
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

# Step 4: Define folio columns
folio_columns = [
    "total_folios_crore",
    "equity_folios_crore",
    "debt_folios_crore",
    "hybrid_folios_crore",
    "others_folios_crore"
]

# Step 5: Check for negative values
for column in folio_columns:
    print(
        f"Negative values in {column}:",
        (df[column] < 0).sum()
    )

# Step 6: Check whether category totals match overall total
category_total = (
    df["equity_folios_crore"]
    + df["debt_folios_crore"]
    + df["hybrid_folios_crore"]
    + df["others_folios_crore"]
)

difference = (df["total_folios_crore"] - category_total).abs()

print(
    "\nRecords where category sum differs from total by more than 0.02 crore:",
    (difference > 0.02).sum()
)

# Step 7: Check duplicate months
print("\nDuplicate months:", df["month"].duplicated().sum())

# Step 8: Check missing values and duplicate rows
print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate rows:", df.duplicated().sum())

# Step 9: Sort records by month
df = df.sort_values(by="month")

# Step 10: Save cleaned dataset
output_file = processed_folder / "clean_industry_folio_count.csv"

df.to_csv(output_file, index=False)

print("\nCleaned Industry Folio data saved successfully!")
print("Output file:", output_file)
print("Final dataset shape:", df.shape)