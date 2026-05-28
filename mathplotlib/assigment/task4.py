import pandas as pd
import matplotlib.pyplot as plt
import numpy as np


df = pd.read_csv("sales.csv")


data = df.head(5)

x = np.arange(len(data['product_id']))
width = 0.5

plt.figure(figsize=(10,5))


plt.bar(x - width/2, data['revenue'], width, label='Revenue')
plt.bar(x + width/2, data['profit'], width, label='Profit')


plt.title("Revenue and Profit Comparison")
plt.xlabel("Product ID")
plt.ylabel("Amount")

plt.xticks(x, data['product_id'])

plt.legend()

plt.show()