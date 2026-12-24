
import pandas as pd
from pathlib import Path

# Step 1: Define file paths
raw_file = Path("data/raw/02_nav_history.csv")
processed_folder = Path("data/processed")

# Step 2: Read the raw CSV file
df = pd.read_csv(raw_file)

# Step 3: Convert date column into datetime format
df["date"] = pd.to_datetime(df["date"])

# Display the data types after conversion
print("\nData types after date conversion:")
print(df.dtypes)

# Step 4: Sort data by scheme code and date
df = df.sort_values(by=["amfi_code", "date"])

print("\nData after sorting:")
print(df.head())

# Step 5: Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Step 6: Check duplicate rows
print("\nDuplicate rows:", df.duplicated().sum())

# Step 7: Check for invalid NAV values
print("\nInvalid NAV values:", (df["nav"] <= 0).sum())

# Step 8: Save cleaned data
output_file = processed_folder / "clean_nav.csv"
df.to_csv(output_file, index=False)

print("\nCleaned NAV data saved successfully!")
print("Output file:", output_file)
print("Final dataset shape:", df.shape)
