# Task 3

import pandas as pd

marks = [78, 85, 90, 66, 72]

data = pd.Series(marks)

print("min marks")
print(data.min())

print("max marks")
print(data.max())

print("sum of marks")
print(data.sum())

print("mean of marks")
print(data.mean())

numbers = data.values

check = list(filter(lambda x: x >= 70, numbers))

print("students passed")
print(check)

print("total passed students")
print(len(check))