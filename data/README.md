
# PesaPap Synthetic Dataset Documentation

## 1. Dataset Overview

This project uses reproducible synthetic datasets representing a simulated Kenyan mobile-money product called PesaPap.

The datasets were generated using Python, NumPy and pandas. They do not contain real customer transactions or real personal account information.

The generator is located at `data/generate_data.py`.

## 2. Dataset Files

| Dataset | Rows | Columns |
|---|---:|---:|
| users.csv | 3,000 | 8 |
| transactions.csv | 15,020 | 9 |
| experiment.csv | 3,000 | 3 |

### Users Dataset

Contains pseudonymous customer registration and profile information.

| Column | Description |
|---|---|
| user_id | Pseudonymous customer identifier |
| signup_date | Customer registration date |
| county | Customer county |
| acquisition_channel | Customer acquisition source |
| age_band | Broad customer age category |
| customer_segment | Customer classification |
| device_type | Device or access channel |
| registration_status | Registration verification status |

### Transactions Dataset

Contains simulated mobile-money transaction records.

| Column | Description |
|---|---|
| txn_id | Unique transaction identifier |
| user_id | Pseudonymous customer identifier |
| txn_date | Transaction date |
| product | Mobile-money product used |
| amount_kes | Transaction amount in Kenyan shillings |
| txn_type | Transaction type |
| payment_channel | App, USSD or agent channel |
| merchant_category | Merchant business category |
| txn_status | Transaction outcome |

### Experiment Dataset

Contains simulated A/B experiment records.

| Column | Description |
|---|---|
| user_id | Pseudonymous customer identifier |
| group | Experiment group A or B |
| converted | Binary conversion outcome (0 or 1) |

## 3. Data Source and Generation

- Source: Original synthetic data generated for this capstone.
- External data source: None.
- Generation script: `data/generate_data.py`.
- Random seed: 77.
- Generation tools: Python, NumPy and pandas.
- Dataset period: January to June 2026.
- Date accessed: 8 December 2026.
- Reproducibility: Running the generator with the same code and random seed reproduces the datasets.

## 4. Licence

The datasets are original synthetic data created for this educational project. No third-party dataset or external dataset licence is used.

## 5. Data Quality Considerations

The generated transaction dataset intentionally includes controlled quality issues for data-cleaning practice:

- 30 missing transaction amounts.
- 20 duplicate transaction records.
- 15 negative transaction amounts.
- 10 invalid transaction status values.
- Inconsistent uppercase formatting in some product values.

These issues will be investigated and addressed during the data-cleaning stage.

## 6. Ethics and Privacy Statement

This project uses synthetic data and does not use actual PesaPap customers or real financial transactions.

Personal and sensitive information:
- No real customer names are included.
- No telephone numbers are included.
- No bank account or mobile-money account numbers are included.
- No real transaction identifiers are included.
- User identifiers are artificial pseudonymous IDs.
- Age is represented using broad age bands rather than exact birth dates.

Privacy protection:
- Customer IDs are artificially generated.
- No direct personal identifiers are published.
- Geographic information is limited to county-level categories.
- No real customer financial records are used.

The published datasets and analytical outputs cannot identify real individuals because they are generated from synthetic records rather than actual customer information.

## 7. Limitations

The datasets simulate customer behaviour and transaction activity. They do not represent actual financial performance, real customer retention or verified business outcomes.

Findings and recommendations must therefore be interpreted as results from a simulated fintech environment, not evidence about a real financial institution.

