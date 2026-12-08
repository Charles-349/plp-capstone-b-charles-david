# PesaPap Mobile Money Analytics – Executive Summary

## 1. Big Idea

This project analyses a simulated Kenyan mobile-money platform, PesaPap, to understand transaction performance, customer activity, product usage, acquisition channels and customer conversion.

The analysis provides a data-driven framework for evaluating payment reliability, identifying valuable transaction categories and understanding customer engagement.

All datasets and findings are synthetic and do not represent actual PesaPap business operations.

## 2. Key Findings

### Transaction Performance

- 14,945 cleaned transactions were analysed.
- 2,982 unique customers were represented.
- 13,730 transactions were successful, producing a success rate of 91.87%.
- 778 transactions failed and 437 were reversed.
- Successful transaction value totalled KES 18,327,240.39.
- Average successful transaction amount was KES 1,334.83.

### Monthly Performance

May recorded the highest successful transaction value at KES 5,165,758.84. June experienced a slight decline to KES 5,000,883.56.

### Product Performance

Send Money generated the highest successful transaction value at KES 6,424,076.33, followed by Merchant Pay at KES 3,641,219.19.

### Acquisition Channels

Social Media generated the highest successful transaction value at KES 5,525,762.82, followed by Agent at KES 5,303,325.25.

### A/B Experiment

Group A achieved a conversion rate of 12.10%, while Group B achieved 15.23%.

The chi-square test produced a p-value of 0.014686, indicating a statistically significant difference at the 5% significance level. Group B recorded a relative conversion lift of 25.87%.

## 3. Recommendations

1. Investigate failed and reversed transactions to identify potential payment reliability improvements.
2. Prioritise monitoring of Send Money because it generated the highest successful transaction value.
3. Investigate the performance of Social Media and Agent acquisition channels before allocating additional acquisition resources.
4. Further evaluate the Group B experiment approach through a properly designed real-world experiment.
5. Monitor monthly transaction performance and customer activity to identify changes in engagement.

## 4. Expected Business Impact

If validated using real operational data, these findings could help a mobile-money provider improve transaction reliability, optimise acquisition spending, strengthen product performance monitoring and improve customer conversion.

The analysis also demonstrates how SQL, Python, statistical testing and visual reporting can support business decision-making.

## 5. Tools and Methodology

- Python and Pandas for data preparation and analysis.
- NumPy for numerical operations.
- SQLite and SQL for querying and aggregation.
- Matplotlib for visualisations.
- SciPy for statistical testing.
- Jupyter Notebook and Google Colab for analysis.

## 6. Limitations

- The datasets are synthetically generated and do not represent actual customers or transactions.
- Acquisition channels and customer characteristics were generated independently of transaction behaviour; therefore, observed differences do not establish causal relationships.
- The six-month observation period limits conclusions about long-term customer retention and churn.
- The A/B experiment is simulated and should not be treated as evidence of actual product performance.
- Results should be validated using real, appropriately governed operational data before business decisions are made.

## 7. Visual Report

The combined dashboard is available at:

`reports/pesapap_dashboard.png`

