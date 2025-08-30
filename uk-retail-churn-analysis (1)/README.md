# UK Retail Churn Analysis

## Business Context
Customer churn increases acquisition costs and reduces profitability. This project analyzes customer behavior to identify churn risk factors and provide retention recommendations for a UK retailer.

## Objective
- Calculate churn (no purchases in 90 days)
- Profile customers by frequency, value, returns
- Recommend actions to reduce churn

## Dataset
- Synthetic transactions: `data/transactions.csv` (InvoiceNo, CustomerID, InvoiceDate, Quantity, UnitPrice, Country, Returned)
- Derived customers: `data/customers.csv`

## Tools
Python (pandas, matplotlib).

## Key Findings (example from synthetic data)
- Many customers have fewer than 5 orders over 2 years.
- Churn is higher among customers with low order frequency and higher return rates.

## Visuals
![Purchase Frequency](dashboards/purchase_frequency.png)
![Churn Distribution](dashboards/churn_distribution.png)

## How to Reproduce
- Run `notebooks/churn.ipynb` or `scripts/churn.py` to re-generate charts.
