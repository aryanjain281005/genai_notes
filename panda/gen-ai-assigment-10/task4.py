#task 4
import pandas as pd
students = {
    'Name': ['Amit', 'Neha', 'Rahul', 'Sneha', 'Pooja'],
    'Marks': [78, 85, 90, 66, 72],
    'Subject': ['Math', 'Math', 'Science', 'Science', 'Math']
}


data = pd.DataFrame(students)

print(data)

print("first three element")
print(data.head(3))


print("last two element")
print(data.tail(2))

print("dataframe shape")
print(data.shape)


print("column name")
print(data.columns)