import pandas as pd
from pathlib import Path

# Step 1: Define file paths
raw_file = Path("data/raw/10_benchmark_indices.csv")
processed_folder = Path("data/processed")

# Step 2: Read the original dataset
df = pd.read_csv(raw_file)

print("Original dataset shape:", df.shape)

# Step 3: Remove unnecessary spaces from index names
df["index_name"] = df["index_name"].str.strip()

# Step 4: Convert date into datetime format
df["date"] = pd.to_datetime(
    df["date"],
    errors="coerce"
)

print("\nDate data type:", df["date"].dtype)
print("Invalid dates:", df["date"].isnull().sum())

# Step 5: Validate closing values
print(
    "\nInvalid closing values:",
    (df["close_value"] <= 0).sum()
)

# Step 6: Check duplicate rows
print("\nDuplicate rows:", df.duplicated().sum())

# Step 7: Check duplicate date-index combinations
print(
    "Duplicate date-index combinations:",
    df.duplicated(
        subset=["date", "index_name"]
    ).sum()
)

# Step 8: Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Step 9: Sort records by index name and date
df = df.sort_values(
    by=["index_name", "date"]
)

# Step 10: Save cleaned dataset
output_file = processed_folder / "clean_benchmark_indices.csv"

df.to_csv(output_file, index=False)

print("\nCleaned Benchmark Indices data saved successfully!")
print("Output file:", output_file)
print("Final dataset shape:", df.shape)