
import pandas as pd
from pathlib import Path

# Step 1: Define file paths
raw_file = Path("data/raw/08_investor_transactions.csv")
processed_folder = Path("data/processed")

# Step 2: Read the raw CSV file
df = pd.read_csv(raw_file)

print("Original dataset shape:", df.shape)

# Step 3: Convert transaction_date into datetime format
df["transaction_date"] = pd.to_datetime(df["transaction_date"])

print("\nData types after date conversion:")
print(df.dtypes)

# Step 4: Standardise transaction types
df["transaction_type"] = df["transaction_type"].str.strip().str.lower()

df["transaction_type"] = df["transaction_type"].replace({
    "sip": "SIP",
    "lumpsum": "Lumpsum",
    "redemption": "Redemption"
})

print("\nTransaction types after standardisation:")
print(df["transaction_type"].value_counts())

# Step 5: Validate transaction amounts
print("\nInvalid transaction amounts:", (df["amount_inr"] <= 0).sum())

# Step 6: Check KYC statuses
print("\nKYC status counts:")
print(df["kyc_status"].value_counts())

# Step 7: Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Step 8: Check duplicate rows
print("\nDuplicate rows:", df.duplicated().sum())

# Step 9: Save cleaned dataset
output_file = processed_folder / "clean_transactions.csv"
df.to_csv(output_file, index=False)

print("\nCleaned transaction data saved successfully!")
print("Output file:", output_file)
print("Final dataset shape:", df.shape)
