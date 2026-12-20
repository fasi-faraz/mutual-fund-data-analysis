# Day 1 – Data Quality Summary

## 1. Overview
Data quality checks were performed on all 10 original mutual fund datasets.

## 2. Results
- Total datasets checked: 10
- Total records: 93,513
- Duplicate rows found: 0
- Datasets with missing values: 1
- Fund master unique scheme codes: 40
- NAV history unique scheme codes: 40
- Missing scheme codes: 0

## 3. Missing Values
The `04_monthly_sip_inflows.csv` dataset contains 12 missing values in the `yoy_growth_pct` column.

These missing values may be expected because year-over-year growth requires previous-year comparison data.

No other missing values were detected.

## 4. Duplicate Records
No duplicate rows were found in any of the 10 datasets.

## 5. Scheme Code Validation
All 40 unique scheme codes in the Fund Master dataset were found in the NAV History dataset.

## 6. Conclusion
All 10 datasets were loaded successfully. No duplicate records were detected. The only identified missing values were in the SIP year-over-year growth column and require contextual interpretation.

Overall, the datasets are suitable for proceeding to further analysis, subject to the documented missing-value observation.

## 7. MFAPI Scheme Code Verification

During live NAV data fetching, some scheme codes provided in the assignment returned different fund names from those expected.

| Expected Fund | Provided Code | Actual API Result |
|---|---:|---|
| HDFC Top 100 | 125497 | SBI Small Cap Fund |
| SBI Bluechip | 119551 | Aditya Birla Banking & PSU Debt Fund |
| ICICI Bluechip | 120503 | Axis ELSS Tax Saver Fund |
| Nippon Large Cap | 118632 | Nippon India Large Cap Fund |
| Axis Bluechip | 119092 | HDFC Money Market Fund |
| Kotak Bluechip | 120841 | Quant Mid Cap Fund |

To obtain the intended large-cap funds, verified alternative scheme codes were used:

- HDFC: 119018
- SBI: 119598
- ICICI Prudential: 120586
- Nippon India: 118632
- Axis: 120465
- Kotak: 120152

The API-returned scheme names were checked before saving the NAV data.

**Observation:** Scheme codes should be verified against the API's returned fund metadata rather than relying only on the supplied code list.


## 8. Understanding AMFI Scheme Codes

AMFI scheme codes are numeric identifiers used to identify individual mutual fund schemes in NAV data.

These codes should be treated as unique identifiers. Their digits do not reliably indicate the fund house, category, plan, or option.

To verify a scheme code, we should check the scheme metadata returned by the MFAPI endpoint instead of assuming that the code belongs to a particular fund.

During this project, some scheme codes provided in the assignment returned different fund names. We verified the API metadata and documented the discrepancies before using the matching scheme codes.

**Data handling note:** Always verify the returned scheme name before downloading and storing NAV data.