# PesaPap Fintech Growth and Retention Analytics

## 1. Business Problem

PesaPap is a simulated Kenyan digital-payments product. Its growth team wants to understand customer transaction behaviour, active usage, acquisition-channel performance and customer retention.

Management needs evidence to decide where to invest in customer acquisition, customer engagement and retention initiatives.

## 2. Project Objectives

This project will:

- Analyse transaction behaviour and transaction value.
- Measure customer activity and engagement.
- Compare acquisition-channel performance.
- Analyse customer retention using monthly signup cohorts.
- Identify customer segments and opportunities to reduce churn.
- Provide evidence-based recommendations to stakeholders.

## 3. Analytical Questions

1. Which acquisition channels bring the most active and valuable customers?
2. Which products and transaction categories generate the highest transaction value?
3. How does customer activity change over time?
4. Which signup cohorts have the strongest retention, and where is churn concentrated?
5. Which customer characteristics are associated with higher transaction activity?

## 4. Dataset

The project will use reproducible synthetic PesaPap datasets generated with Python.

The datasets will include pseudonymous user records, mobile-money transactions and experiment records. Dataset sizes, fields, data source, licence and generation instructions will be documented in `data/README.md`.

## 5. Tools and Technologies

- Python
- pandas
- NumPy
- Matplotlib
- SciPy
- SQLite
- SQL
- Google Colab
- Looker Studio
- Microsoft Excel
- GitHub

## 6. Repository Structure

The repository will contain:

- `data/` - Dataset documentation and generator.
- `src/` - Reusable data-cleaning functions.
- `notebooks/` - Cleaning, EDA and analysis notebooks.
- `sql/` - Commented analytical SQL queries.
- `reports/` - Executive summary, visual report and presentation slides.
- `requirements.txt` - Python dependencies.

## 7. How to Run

1. Clone the public GitHub repository.
2. Install dependencies using `pip install -r requirements.txt`.
3. Generate the datasets using the provided generator script.
4. Run the notebooks in order:
   - `notebooks/01_cleaning.ipynb`
   - `notebooks/02_eda.ipynb`
   - `notebooks/03_analysis.ipynb`
5. Open the generated dashboard and stakeholder reports.

Detailed instructions will be finalized after the data pipeline and dashboard are completed.

## Visual Dashboard

The PesaPap executive performance dashboard presents transaction performance, product performance, acquisition channel performance and A/B experiment results.

[View PesaPap Executive Dashboard](reports/pesapap_dashboard.png)

## 9. Key Findings and Recommendations

To be completed after the analysis is validated.

## 10. Author

**Author:** Charles David  
**Track:** B - Fintech and Mobile Money  
**Project:** PLP Assignment 6A - End-to-End Capstone Project
