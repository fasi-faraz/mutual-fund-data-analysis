# BlueStock Mutual Fund Data Analysis
## Data Dictionary

### 1. Project Overview

This document describes the structure of the SQLite database used in the BlueStock Mutual Fund Data Analysis project.

The database contains six tables designed to store mutual fund information, historical NAV data, investor transactions, fund performance, and Assets Under Management (AUM).

The purpose of this data dictionary is to explain the columns, data types, and meanings of each table to make the database easier to understand and analyse.



---

### 2. Table: dim_fund

**Description:** Stores the master information of all mutual fund schemes available in the dataset.

| Column Name | Data Type | Description |
|---|---|---|
| amfi_code | INTEGER | Unique identifier assigned to a mutual fund scheme. Primary Key. |
| scheme_name | TEXT | Name of the mutual fund scheme. |
| fund_house | TEXT | Name of the mutual fund company. |
| category | TEXT | Main category of the fund, such as Equity or Debt. |
| sub_category | TEXT | Specific type of mutual fund scheme. |
| plan | TEXT | Investment plan, such as Regular or Direct. |
| launch_date | TEXT | Date when the mutual fund scheme was launched. |
| benchmark | TEXT | Benchmark index used to compare fund performance. |
| expense_ratio_pct | REAL | Annual expense ratio charged by the fund, expressed as a percentage. |
| exit_load_pct | REAL | Exit load percentage charged when an investor redeems units. |
| min_sip_amount | REAL | Minimum amount required to start a SIP. |
| min_lumpsum_amount | REAL | Minimum amount required for a one-time investment. |
| fund_manager | TEXT | Name of the fund manager. |
| risk_category | TEXT | Risk level associated with the mutual fund scheme. |
| sebi_category_code | TEXT | SEBI category identifier for the scheme. |


---

### 3. Table: dim_date

**Description:** Stores unique dates and their calendar information. It helps analyse mutual fund data by day, month, quarter, and year.

| Column Name | Data Type | Description |
|---|---|---|
| date_id | INTEGER | Unique identifier for each date. Primary Key. |
| date | TEXT | Actual calendar date in YYYY-MM-DD format. |
| year | INTEGER | Year extracted from the date. |
| month | INTEGER | Month number (1–12). |
| day | INTEGER | Day of the month (1–31). |
| month_name | TEXT | Name of the month, such as January or February. |
| quarter | TEXT | Financial calendar quarter label stored for the date, such as Q1 or Q2. |


---

### 4. Table: fact_nav

**Description:** Stores historical Net Asset Value (NAV) records for mutual fund schemes on different dates.

| Column Name | Data Type | Description |
|---|---|---|
| nav_id | INTEGER | Unique identifier for each NAV record. Primary Key. |
| amfi_code | INTEGER | Identifies the mutual fund scheme. Foreign Key referencing dim_fund. |
| date_id | INTEGER | Identifies the NAV date. Foreign Key referencing dim_date. |
| nav | REAL | Net Asset Value per unit of the mutual fund scheme. |

**Unique Constraint:** The combination of `amfi_code` and `date_id` must be unique. This prevents duplicate NAV records for the same scheme on the same date.


---

### 5. Table: fact_transactions

**Description:** Stores investor transaction records, including SIP, Lumpsum, and Redemption transactions.

| Column Name | Data Type | Description |
|---|---|---|
| transaction_id | INTEGER | Unique identifier for each transaction. Primary Key. |
| investor_id | TEXT | Unique identifier assigned to an investor. |
| transaction_date_id | INTEGER | Identifies the transaction date. Foreign Key referencing dim_date. |
| amfi_code | INTEGER | Identifies the mutual fund scheme. Foreign Key referencing dim_fund. |
| transaction_type | TEXT | Type of transaction: SIP, Lumpsum, or Redemption. |
| amount_inr | REAL | Transaction amount in Indian Rupees. |
| state | TEXT | State where the investor is located. |
| city | TEXT | City where the investor is located. |
| city_tier | TEXT | Classification of the city based on its tier. |
| age_group | TEXT | Age group of the investor. |
| gender | TEXT | Gender information recorded in the dataset. |
| annual_income_lakh | REAL | Investor's annual income in lakh rupees. |
| payment_mode | TEXT | Payment method used for the transaction. |
| kyc_status | TEXT | Know Your Customer verification status. |

**Foreign Key Relationships:**
- `transaction_date_id` references `dim_date(date_id)`.
- `amfi_code` references `dim_fund(amfi_code)`.



---

---

---

### 6. Table: fact_performance

**Description:** Stores performance and risk-related metrics for mutual fund schemes.

| Column Name | Data Type | Description |
|---|---|---|
| amfi_code | INTEGER | Unique mutual fund scheme identifier. Primary Key and Foreign Key referencing dim_fund. |
| scheme_name | TEXT | Name of the mutual fund scheme. |
| fund_house | TEXT | Name of the mutual fund company. |
| category | TEXT | Main category of the fund. |
| plan | TEXT | Investment plan, such as Regular or Direct. |
| return_1yr_pct | REAL | Fund return over one year, expressed as a percentage. |
| return_3yr_pct | REAL | Fund return over three years, expressed as a percentage. |
| return_5yr_pct | REAL | Fund return over five years, expressed as a percentage. |
| benchmark_3yr_pct | REAL | Benchmark return over three years, expressed as a percentage. |
| alpha | REAL | Measures the fund's excess return compared with its expected return. |
| beta | REAL | Measures the fund's sensitivity to market movements. |
| sharpe_ratio | REAL | Measures risk-adjusted returns. |
| sortino_ratio | REAL | Measures returns relative to downside risk. |
| std_dev_ann_pct | REAL | Annualised standard deviation, measuring the volatility of fund returns. |
| max_drawdown_pct | REAL | Largest percentage decline from a peak to a subsequent trough. |
| aum_crore | REAL | Assets Under Management in crore rupees. |
| expense_ratio_pct | REAL | Annual expense ratio expressed as a percentage. |
| morningstar_rating | REAL | Morningstar rating value stored as a real number. |
| risk_grade | TEXT | Risk classification assigned to the fund. |
---

### 7. Table: fact_aum

**Description:** Stores Assets Under Management (AUM) information for different mutual fund houses across reporting dates.

| Column Name | Data Type | Description |
|---|---|---|
| aum_id | INTEGER | Unique identifier for each AUM record. Primary Key. |
| date_id | INTEGER | Identifies the reporting date. Foreign Key referencing dim_date. |
| fund_house | TEXT | Name of the mutual fund company. |
| aum_lakh_crore | REAL | Assets Under Management measured in lakh crore rupees. |
| aum_crore | REAL | Assets Under Management measured in crore rupees. |
| num_schemes | INTEGER | Total number of mutual fund schemes managed by the fund house. |

**Unique Constraint:** The combination of `date_id` and `fund_house` must be unique.


