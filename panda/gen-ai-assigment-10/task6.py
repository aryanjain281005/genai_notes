#task 6

import pandas as pd

students = {
    'Name': ['Amit', 'Neha', 'Rahul', 'Sneha', 'Pooja'],
    'Marks': [78, 85, 90, 66, 72],
    'Subject': ['Math', 'Math', 'Science', 'Science', 'Math']
}

data = pd.DataFrame(students)

print("students who scored more than 75 marks\n")
print(data[data['Marks'] > 75])

print("\nstudents belonging to Math subject\n")
print(data[data['Subject'] == 'Math'])

avg = data['Marks'].mean()

print("\nstudents who scored more than average marks\n")
print(data[data['Marks'] > avg])

print("\nstudents who failed\n")
print(data[data['Marks'] < 70])