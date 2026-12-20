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