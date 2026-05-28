
import pandas as pd


marks = [78, 85, 90, 66, 72]

s = pd.Series(marks)


print("Series:\n")
print(s)


print("\nSeries Values:")
print(s.values)


print("\nIndex:")
print(s.index)

print("\ndtype:")
print(s.dtype)

print("\nFirst Element:")
print(s[0])


print("\nlast two Element:")
print(s[3],s[4])
