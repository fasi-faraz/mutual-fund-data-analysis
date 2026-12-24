
import pandas as pd
from pathlib import Path

# Step 1: Define file paths
raw_file = Path("data/raw/07_scheme_performance.csv")
processed_folder = Path("data/processed")

# Step 2: Read the raw CSV file
df = pd.read_csv(raw_file)

print("Original dataset shape:", df.shape)

# Step 3: Define numeric performance columns
numeric_columns = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct",
    "benchmark_3yr_pct",
    "alpha",
    "beta",
    "sharpe_ratio",
    "sortino_ratio",
    "std_dev_ann_pct",
    "max_drawdown_pct",
    "aum_crore",
    "expense_ratio_pct"
]

# Convert columns into numeric format
for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

print("\nData types after numeric conversion:")
print(df[numeric_columns].dtypes)

# Step 4: Check missing values after conversion
print("\nMissing values after numeric conversion:")
print(df[numeric_columns].isnull().sum())

# Step 5: Validate expense ratios
invalid_expense = df[
    (df["expense_ratio_pct"] < 0.1) |
    (df["expense_ratio_pct"] > 2.5)
]

print("\nInvalid expense ratio records:")
print(invalid_expense[["scheme_name", "expense_ratio_pct"]])

print("\nTotal invalid expense ratios:", len(invalid_expense))

# Step 6: Check duplicate rows
print("\nDuplicate rows:", df.duplicated().sum())

# Step 7: Save cleaned dataset
output_file = processed_folder / "clean_performance.csv"
df.to_csv(output_file, index=False)

print("\nCleaned performance data saved successfully!")
print("Output file:", output_file)
print("Final dataset shape:", df.shape)
