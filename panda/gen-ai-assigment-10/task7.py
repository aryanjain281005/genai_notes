#task 7

import pandas as pd

students = {
    'Name': ['Amit', 'Neha', 'Rahul', 'Sneha', 'Pooja'],
    'Marks': [78, 85, 90, 66, 72],
    'Subject': ['Math', 'Math', 'Science', 'Science', 'Math']
}

data = pd.DataFrame(students)
print(data)


new = data.groupby('Subject')['Marks'].mean()
print(f"average marks in {new.index[0]} is {new.values[0]} ")
print(f"average marks in {new.index[1]} is {new.values[1]} ")

count = data['Subject'].value_counts()
print(f"total student in {count.index[0]} is {count.values[0]}")
print(f"total student in {count.index[1]} is {count.values[1]}")

max_marks = data.groupby('Subject')['Marks'].max()

print(f"maximum marks in {max_marks.index[0]} is {max_marks.values[0]}")
print(f"maximum marks in {max_marks.index[1]} is {max_marks.values[1]}")
