import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("sales.csv")

plt.figure(figsize=(8,5))

plt.scatter(df['quantity'], df['revenue'])


plt.title("Quantity vs Revenue")
plt.xlabel("Quantity")
plt.ylabel("Revenue")

plt.grid(True)
plt.show()