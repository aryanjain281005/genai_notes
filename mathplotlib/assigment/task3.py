import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("sales.csv")


data = df.head(10)

plt.figure(figsize=(10,5))

plt.bar(data['product_id'], data['revenue'])

plt.title("Revenue by Product")
plt.xlabel("Product ID")
plt.ylabel("Revenue")

plt.xticks(rotation=45)

plt.show()





plt.figure(figsize=(10,5))

plt.barh(data['product_id'], data['revenue'])


plt.title("Revenue by Product")
plt.xlabel("Revenue")
plt.ylabel("Product ID")

plt.show()