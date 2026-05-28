import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("sales.csv")

# 
data = df.head(5)


plt.figure(figsize=(8,8))

plt.pie(
    data['revenue'],
    labels=data['product_id'],
    autopct='%1.1f%%'
)


plt.title("Revenue Share by Product")

plt.show()