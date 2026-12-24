import pandas as pd
from pathlib import Path

# Step 1: Define file paths
raw_file = Path("data/raw/05_category_inflows.csv")
processed_folder = Path("data/processed")

# Step 2: Read the original dataset
df = pd.read_csv(raw_file)

print("Original dataset shape:", df.shape)

# Step 3: Remove unnecessary spaces
df["category"] = df["category"].str.strip()

# Step 4: Convert month into datetime format
df["month"] = pd.to_datetime(
    df["month"],
    format="%Y-%m",
    errors="coerce"
)

print("\nMonth data type:", df["month"].dtype)
print("Invalid months:", df["month"].isnull().sum())

# Step 5: Validate net inflow values
print(
    "\nMissing or invalid inflow values:",
    df["net_inflow_crore"].isnull().sum()
)

print(
    "Negative net inflow records:",
    (df["net_inflow_crore"] < 0).sum()
)

# Step 6: Check duplicate records
print("\nDuplicate rows:", df.duplicated().sum())

print(
    "Duplicate month-category combinations:",
    df.duplicated(subset=["month", "category"]).sum()
)

# Step 7: Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Step 8: Sort records
df = df.sort_values(by=["month", "category"])

# Step 9: Save cleaned dataset
output_file = processed_folder / "clean_category_inflows.csv"

df.to_csv(output_file, index=False)

print("\nCleaned Category Inflows data saved successfully!")
print("Output file:", output_file)
print("Final dataset shape:", df.shape)