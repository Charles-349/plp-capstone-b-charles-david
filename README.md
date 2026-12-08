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

## 9. Key
