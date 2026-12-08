# PesaPap Mobile Money Analytics – Executive Summary

## 1. Big Idea

This project analyses a simulated Kenyan mobile-money product to understand transaction performance, customer activity, product value, acquisition-channel performance and conversion behaviour.

The objective is to demonstrate how data analytics can support better customer experience and growth decisions through data cleaning, exploratory analysis, SQL and statistical testing.

## 2. Key Findings

- **Data quality:** 15,020 original transaction records were cleaned, resulting in 14,945 valid transactions.
- **Transaction success:** 13,730 transactions were successful, representing a success rate of 91.87%.
- **Transaction value:** Successful transactions generated KES 18,327,240.39, with an average transaction amount of KES 1,334.83.
- **Product performance:** Send Money generated the highest successful transaction value at KES 6,424,076.33.
- **Acquisition channels:** Social Media recorded the highest successful transaction value at KES 5,525,762.82.
- **Monthly performance:** May recorded the highest successful transaction value at KES 5,165,758.84.
- **A/B experiment:** Group B recorded a conversion rate of 15.23%, compared with 12.10% for Group A. The chi-square test produced a p-value of 0.014686, indicating a statistically significant difference at the 5% level.

## 3. Recommendations

1. Investigate failed and reversed transactions to identify potential payment reliability issues.
2. Monitor Send Money performance because it generated the highest product transaction value.
3. Evaluate Social Media and Agent acquisition channels using actual campaign costs and customer-quality measures.
4. Conduct further controlled experiments to validate the Group B conversion improvement before making implementation decisions.
5. Continue monitoring customer activity and cohort retention over longer periods.

## 4. Potential Business Impact

Applying these analytical methods to real operational data could help a mobile-money provider improve transaction monitoring, make better-informed acquisition decisions and evaluate customer-conversion initiatives.

The analysis also demonstrates how combining Python, SQL, statistical testing and visual reporting can support evidence-based business decisions.

## 5. Limitations

- The datasets are synthetic and do not represent actual PesaPap customer or business performance.
- Acquisition channels and customer characteristics were generated independently of transaction behaviour; therefore, observed differences do not establish causal relationships.
- The observation period is limited to January–June 2026.
- Later customer cohorts have shorter observation windows, limiting direct comparisons of retention.
- The A/B experiment results are simulated and should not be treated as evidence of real-world conversion improvements.

## Conclusion

The project demonstrates an end-to-end data analytics workflow, from data-quality assessment and cleaning to exploratory analysis, SQL querying, KPI reporting, statistical testing and business recommendations.

The results provide a simulated example of how data analytics can support financial-service performance monitoring and customer-growth decisions.
