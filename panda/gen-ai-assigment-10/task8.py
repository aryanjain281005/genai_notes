#task 8

import pandas as pd

students = {
    'Name': ['Amit', 'Neha', 'Rahul', 'Sneha', 'Pooja'],
    'Marks': [78, 85, 90, 66, 72],
    'Subject': ['Math', 'Math', 'Science', 'Science', 'Math']
}

data = pd.DataFrame(students)


data.plot(x='Name', y='Marks', kind='bar')

data['Marks'].plot(kind='line')


data['Marks'].plot(kind='hist')