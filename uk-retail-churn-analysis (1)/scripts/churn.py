import pandas as pd
import matplotlib.pyplot as plt

customers = pd.read_csv('data/customers.csv', parse_dates=['first_order','last_order'])

plt.figure()
plt.hist(customers['total_orders'], bins=30)
plt.title('Customer Purchase Frequency')
plt.xlabel('Orders per Customer')
plt.ylabel('Number of Customers')
plt.savefig('dashboards/purchase_frequency.png', dpi=140, bbox_inches='tight')

plt.figure()
churn_counts = customers['churn'].value_counts().sort_index()
plt.bar(['Active','Churned'], churn_counts.values)
plt.title('Churn Status Distribution')
plt.ylabel('Customers')
plt.savefig('dashboards/churn_distribution.png', dpi=140, bbox_inches='tight')
