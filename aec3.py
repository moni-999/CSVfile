

# Import pandas
import pandas as pd

# -------- Test Case 1 --------
# Load COVID-19 dataset and display first five records

print("Test Case 1: COVID-19 Dataset")

covid_data = pd.read_csv("covid_data.csv")   # CSV file name

print("\nFirst 5 records:")
print(covid_data.head())

print("\nLast 5 records:")
print(covid_data.tail())

print("\nDataset Information:")
covid_data.info()

print("\nStatistical Summary:")
print(covid_data.describe())


# -------- Test Case 2 --------
# Load employee dataset and summarize statistics

print("\n\nTest Case 2: Employee Dataset")

employee_data = pd.read_csv("employee_data.csv")

print("\nFirst 5 records:")
print(employee_data.head())

print("\nDataset Information:")
employee_data.info()

print("\nStatistical Summary:")
print(employee_data.describe())