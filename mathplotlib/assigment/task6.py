import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv("sales.csv")

# Histogram
plt.figure(figsize=(8,5))

plt.hist(df['profit'], bins=10)

# Title and Labels
plt.title("Profit Distribution")
plt.xlabel("Profit")
plt.ylabel("Frequency")

plt.grid(True)

plt.show()