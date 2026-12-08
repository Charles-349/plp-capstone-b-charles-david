# PesaPap Fintech Growth and Retention Analytics

## 1. Business Problem

PesaPap is a simulated Kenyan digital-payments product. Its growth team wants to understand customer transaction behaviour, active usage, acquisition-channel performance and customer retention.

Management needs evidence to decide where to invest in customer acquisition, customer engagement and retention initiatives.

This project demonstrates how data analytics can support these decisions using Python, SQL, exploratory data analysis and statistical testing.

## 2. Project Objectives

This project aims to:

- Analyse transaction behaviour and transaction value.
- Measure customer activity and engagement.
- Compare acquisition-channel performance.
- Analyse customer retention using monthly signup cohorts.
- Identify customer segments and opportunities to improve retention.
- Provide evidence-based recommendations to stakeholders.

## 3. Analytical Questions

1. Which acquisition channels bring the most active and valuable customers?
2. Which products and transaction categories generate the highest transaction value?
3. How does customer activity change over time?
4. Which signup cohorts have the strongest retention, and where is churn concentrated?
5. Which customer characteristics are associated with higher transaction activity?

## 4. Dataset

The project uses reproducible synthetic PesaPap datasets generated with Python.

| Dataset | Rows | Columns |
|---|---:|---:|
| Users | 3,000 | 8 |
| Transactions (original) | 15,020 | 9 |
| Experiment | 3,000 | 3 |

The datasets contain pseudonymous user records, mobile-money transactions and simulated A/B experiment records.

The transaction data covers January to June 2026. The generator uses a fixed random seed to support reproducibility.

**Important:** These are synthetic datasets. They do not represent actual PesaPap customers, transactions or business performance.

Dataset fields, generation instructions, data quality considerations and the Ethics & Privacy Statement are documented in `data/README.md`.

## 5. Tools and Technologies

- Python
- pandas
- NumPy
- Matplotlib
- SciPy
- SQLite
- SQL
- Jupyter Notebook
- Google Colab
- GitHub

## 6. Repository Structure

```text
plp-capstone-b-charles-david/
│
├── data/
│   ├── README.md
│   └── generate_data.py
│
├── src/
│   └── cleaning.py
│
├── notebooks/
│   ├── README.md
│   ├── 01_cleaning.ipynb
│   ├── 02_eda.ipynb
│   └── 03_analysis.ipynb
│
├── sql/
│   └── queries.sql
│
├── reports/
│   ├── executive_summary.md
│   ├── pesapap_dashboard.png
│   └── slides.pdf
│
├── requirements.txt
└── README.md
```

The `reports/` folder also contains supporting analytical charts.

## 7. How to Run

### Requirements

Python 3.9 or later is recommended.

### Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/Charles-349/plp-capstone-b-charles-david.git
   ```

2. Navigate into the project directory:

   ```bash
   cd plp-capstone-b-charles-david
   ```

3. Install the required dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Generate the datasets:

   ```bash
   python data/generate_data.py
   ```

5. Run the notebooks in the following order:

   - `notebooks/01_cleaning.ipynb`
   - `notebooks/02_eda.ipynb`
   - `notebooks/03_analysis.ipynb`

The cleaning notebook audits and cleans the transaction data and loads the resulting tables into SQLite. The EDA and analysis notebooks perform exploratory analysis, SQL queries, KPI calculations and statistical testing.

The generated CSV files and SQLite database are excluded from Git through `.gitignore`. Run the generator before executing the notebooks.

## 8. Visual Dashboard and Reports

The PesaPap executive dashboard presents key performance indicators, monthly successful transaction value, product performance, acquisition-channel performance and A/B experiment results.

**[View the PesaPap Executive Dashboard](reports/pesapap_dashboard.png)**

Additional project reports:

- [Executive Summary](reports/executive_summary.md)
- [Presentation Slides](reports/slides.pdf)

## 9. Key Findings and Recommendations

### Key Findings

- **Data quality:** 15,020 original transaction records were cleaned, resulting in 14,945 valid transactions.
- **Transaction success:** 13,730 transactions were successful, representing a success rate of 91.87%.
- **Transaction value:** Successful transactions generated KES 18,327,240.39, with an average transaction amount of KES 1,334.83.
- **Product performance:** Send Money generated the highest successful transaction value at KES 6,424,076.33.
- **Acquisition channels:** Social Media recorded the highest successful transaction value at KES 5,525,762.82.
- **Monthly performance:** May recorded the highest successful transaction value at KES 5,165,758.84.
- **A/B experiment:** Group B recorded a conversion rate of 15.23%, compared with 12.10% for Group A. The chi-square test produced a p-value of 0.014686, indicating a statistically significant difference at the 5% significance level.

### Recommendations

1. Investigate failed and reversed transactions to identify potential payment reliability issues.
2. Monitor Send Money performance because it generated the highest product transaction value.
3. Evaluate Social Media and Agent acquisition channels using actual campaign costs and customer-quality measures.
4. Conduct further controlled experiments to validate the Group B conversion improvement before making implementation decisions.
5. Continue monitoring customer activity and cohort retention over longer periods.

### Limitations

- The datasets are synthetic and do not represent actual PesaPap business performance.
- Acquisition channels and customer characteristics were generated independently of transaction behaviour; observed differences do not establish causal relationships.
- The analysis covers January to June 2026.
- Later customer cohorts have shorter observation periods, limiting direct retention comparisons.
- The A/B experiment is simulated and should not be treated as evidence of real-world conversion improvements.

## 10. Author

**Author:** Charles David  
**Track:** B - Fintech and Mobile Money  
**Project:** PLP Assignment 6A - End-to-End Capstone Project

**GitHub Repository:**  
https://github.com/Charles-349/plp-capstone-b-charles-david
