import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("sales.csv")


df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')


df['month_name'] = df['order_date'].dt.month_name()


revenue_by_month = df.groupby('month_name')['revenue'].sum()

x = revenue_by_month.index
y = revenue_by_month.values

plt.figure(figsize=(10,5))
plt.plot(x, y, marker='o')
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.show()