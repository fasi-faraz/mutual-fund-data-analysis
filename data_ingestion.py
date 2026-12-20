
import pandas as pd
import os

# ==========================================
# PART 1: LOAD AND INSPECT ALL CSV DATASETS
# ==========================================

data_folder = "data/raw"

# Get all CSV files
files = sorted(
    file for file in os.listdir(data_folder)
    if file.endswith(".csv")
)

print("Total CSV files:", len(files))

# Load and inspect each dataset
for file in files:

    file_path = os.path.join(data_folder, file)

    df = pd.read_csv(file_path)

    print("\n" + "=" * 60)
    print("FILE:", file)
    print("=" * 60)

    print("\nDataset Shape:")
    print(df.shape)

    print("\nColumn Data Types:")
    print(df.dtypes)

    print("\nFirst 5 Rows:")
    print(df.head())


# ==========================================
# PART 2: FUND MASTER ANALYSIS
# ==========================================

fund_master = pd.read_csv(
    "data/raw/01_fund_master.csv"
)

print("\n" + "=" * 60)
print("FUND MASTER ANALYSIS")
print("=" * 60)

print("\nUnique Fund Houses:")
print(fund_master["fund_house"].unique())

print("\nUnique Categories:")
print(fund_master["category"].unique())

print("\nUnique Sub-Categories:")
print(fund_master["sub_category"].unique())

print("\nUnique Risk Categories:")
print(fund_master["risk_category"].unique())


# ==========================================
# PART 3: FUND CODE VALIDATION
# ==========================================

# Load original NAV history
nav_history = pd.read_csv("data/raw/02_nav_history.csv")

# Extract unique scheme codes
fund_codes = set(fund_master["amfi_code"].dropna().unique())
nav_codes = set(nav_history["amfi_code"].dropna().unique())

# Compare both datasets
missing_codes = fund_codes - nav_codes

print("\n" + "=" * 60)
print("FUND CODE VALIDATION")
print("=" * 60)

print("Fund Master unique codes:", len(fund_codes))
print("NAV History unique codes:", len(nav_codes))
print("Missing codes:", len(missing_codes))

if missing_codes:
    print("\nMissing Scheme Codes:")
    print(sorted(missing_codes))
else:
    print("\nAll Fund Master codes exist in NAV History.")

print("\nValidation completed.")

# ==========================================
# PART 4: DATA QUALITY CHECKS
# ==========================================

print("\n" + "=" * 60)
print("DATA QUALITY CHECKS")
print("=" * 60)

# Check the original 10 datasets
for i in range(1, 11):

    filename = f"{i:02d}_"

    matching_files = [
        file for file in os.listdir(data_folder)
        if file.startswith(filename) and file.endswith(".csv")
    ]

    if matching_files:
        file_path = os.path.join(data_folder, matching_files[0])
        df = pd.read_csv(file_path)

        print(f"\nDataset: {matching_files[0]}")
        print("Total rows:", len(df))
        print("Duplicate rows:", df.duplicated().sum())

        missing_values = df.isnull().sum()
        missing_values = missing_values[missing_values > 0]

        if len(missing_values) > 0:
            print("Missing values:")
            print(missing_values)
        else:
            print("Missing values: None")

print("\nData quality checks completed.")