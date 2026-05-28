#task5
import pandas as pd
students = {
    'Name': ['Amit', 'Neha', 'Rahul', 'Sneha', 'Pooja'],
    'Marks': [78, 85, 90, 66, 72],
    'Subject': ['Math', 'Math', 'Science', 'Science', 'Math']
}


data = pd.DataFrame(students)
print("using info")
print(data.info())

print("using describe")
print(data.describe())

print("using head")
print(data.head())

print("using tail")
print(data.tail())

print(data.sort_values("Marks",ascending=False))
print("after reseting index")
new_data = data.sort_values("Marks",ascending=False).reset_index(drop=True
)
print(new_data)