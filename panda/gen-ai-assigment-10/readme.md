# Assignment 10: Pandas (Series, DataFrame, Functions, Filtering & Analysis)

## Overview

This assignment focuses on basic Pandas operations including:

* Pandas Series
* Mathematical operations on Series
* Python functionalities on Series
* Creating and working with DataFrames
* Important DataFrame functions
* Filtering & basic analysis
* Simple plotting using Pandas built-in plotting

No advanced EDA, Machine Learning, or complex visualizations were used.

---

# Tasks Completed

## Task 1: Pandas Series Basics

Performed:

* Imported pandas
* Created a Pandas Series
* Printed:

  * Series values
  * Index
  * Data type
* Accessed:

  * First element
  * Last two elements

### Concepts Used

* pd.Series()
* values
* index
* dtype
* Indexing & slicing

---

## Task 2: Mathematical Operations on Series

Performed operations on marks Series:

* Added 5 marks
* Subtracted 2 marks
* Multiplied marks by 1.05
* Divided marks by 2

### Concepts Used

* Vectorized operations in Pandas
* Arithmetic operations on Series

---

## Task 3: Python Functionalities on Series

Performed:

* Maximum marks
* Minimum marks
* Sum of marks
* Mean marks
* Lambda function for pass/fail condition
* Counted passed students

### Concepts Used

* max()
* min()
* sum()
* mean()
* lambda function
* filter()

---

## Task 4: Create a DataFrame

Created a students DataFrame and:

* Printed first 3 rows
* Printed last 2 rows
* Printed DataFrame shape
* Printed column names

### Concepts Used

* pd.DataFrame()
* head()
* tail()
* shape
* columns

---

## Task 5: Important DataFrame Functions

Used:

* info()
* describe()
* head()
* tail()
* sort_values()
* reset_index()

### Concepts Used

* DataFrame summary functions
* Sorting
* Resetting indexes

---

## Task 6: Filtering & Conditional Selection

Performed filtering for:

* Students scoring more than 75
* Students belonging to Math subject
* Students scoring more than average marks
* Students who failed

### Concepts Used

* Conditional filtering
* Boolean indexing
* mean()

---

## Task 7: Grouping & Basic Analysis

Performed:

* Average marks per subject
* Count students per subject
* Maximum marks per subject

### Concepts Used

* groupby()
* mean()
* count()
* max()
* value_counts()

---

## Task 8: Pandas Plotting

Created:

* Bar graph
* Line graph
* Histogram

### Concepts Used

* plot()
* kind='bar'
* kind='line'
* kind='hist'

---

## Task 9: Mini Use Case - Sales Data Analysis

Performed:

* Total revenue
* Average daily revenue
* Day with highest revenue
* Days where revenue > average
* Revenue vs Day plot

### Concepts Used

* sum()
* mean()
* max()
* Conditional filtering
* Pandas plotting

---

# Libraries Used

```python
import pandas as pd
```

---

# Key Learning Outcomes

Through this assignment, the following concepts were learned:

* Creating and manipulating Series
* Working with DataFrames
* Mathematical operations in Pandas
* Data filtering
* Grouping and aggregation
* Basic data analysis
* Built-in Pandas plotting
* Lambda functions
* Sorting and indexing

---

# Conclusion

This assignment helped in understanding the fundamentals of Pandas for data analysis. It covered Series, DataFrames, filtering, grouping, aggregation, and basic plotting techniques which are essential for beginner-level data analysis projects.
