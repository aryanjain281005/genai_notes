import pandas as pd


marks = [78, 85, 90, 66, 72]

data = pd.Series(marks)
print(data)

print("adding 5 marks each")
print(data+5)

print("sub 2 marks each")
print(data-2)

print("multiply 1.05 marks each")
print(data*1.05)

print("divide by 2 marks each")
print(data/2)