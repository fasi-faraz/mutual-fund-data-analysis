
import requests
import pandas as pd
import os

# Verified scheme codes
scheme_codes = {
    119018: "HDFC Large Cap",
    119598: "SBI Large Cap",
    120586: "ICICI Prudential Large Cap",
    118632: "Nippon India Large Cap",
    120465: "Axis Large Cap",
    120152: "Kotak Large Cap"
}

output_folder = "data/raw"
os.makedirs(output_folder, exist_ok=True)

all_nav_data = []

for scheme_code, fund_label in scheme_codes.items():

    print("\n" + "=" * 60)
    print("Fetching:", fund_label)
    print("Scheme Code:", scheme_code)

    try:
        api_url = f"https://api.mfapi.in/mf/{scheme_code}"

        response = requests.get(api_url, timeout=30)
        response.raise_for_status()

        api_data = response.json()

        fund_name = api_data["meta"]["scheme_name"]

        nav_df = pd.DataFrame(api_data["data"])

        nav_df["amfi_code"] = scheme_code
        nav_df["scheme_name"] = fund_name

        output_file = os.path.join(
            output_folder,
            f"nav_{scheme_code}.csv"
        )

        nav_df.to_csv(output_file, index=False)

        all_nav_data.append(nav_df)

        print("Actual Fund Name:", fund_name)
        print("Records:", len(nav_df))
        print("Saved:", output_file)

    except Exception as error:
        print("Failed:", fund_label)
        print("Error:", error)

# Combine all six funds into one CSV
if all_nav_data:
    combined_df = pd.concat(all_nav_data, ignore_index=True)

    combined_file = os.path.join(
        output_folder,
        "combined_live_nav.csv"
    )

    combined_df.to_csv(combined_file, index=False)

    print("\n" + "=" * 60)
    print("COMBINED NAV DATA")
    print("Total Records:", len(combined_df))
    print("Unique Funds:", combined_df["amfi_code"].nunique())
    print("Saved:", combined_file)

print("\nNAV fetching process completed!")
