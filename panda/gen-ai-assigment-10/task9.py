#task9

import pandas as pd

sales = {
    'Day': ['Mon', 'Tue', 'Wed', 'Thu', 'Fri'],
    'Revenue': [1200, 1500, 900, 2000, 1800]
}

data = pd.DataFrame(sales)


total_revenue = data['Revenue'].sum()
print("total revenue")
print(total_revenue)


avg_revenue = data['Revenue'].mean()
print("\naverage revenue")
print(avg_revenue)


highest_day = data[data['Revenue'] == data['Revenue'].max()]

print("\nday with highest revenue")
print(highest_day['Day'].values[0])


newdata = data[data['Revenue'] > avg_revenue]

print("\ndays where revenue is greater than average")
print(newdata['Day'].values)


data.plot(x='Day', y='Revenue', kind='bar')