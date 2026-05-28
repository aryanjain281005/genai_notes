import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("sales.csv")


data = df.head(5)


plt.figure(figsize=(10,5))

plt.bar(data['product_id'], data['revenue'], label='Revenue')

plt.bar(
    data['product_id'],
    data['profit'],
    bottom=data['revenue'],
    label='Profit'
)


plt.title("Stacked Revenue and Profit")
plt.xlabel("Product ID")
plt.ylabel("Amount")

plt.legend()

plt.show()