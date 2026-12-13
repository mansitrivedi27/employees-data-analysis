import pandas as pd

df = pd.read_csv("employee.csv")

print("Employee Dataset:")
print(df.head())

print("\nDataset Information:")
df.info()

average_salary = df["Salary"].mean()
print("\nAverage Employee Salary:")
print(average_salary)

department_count = df["Department"].value_counts()
print("\nDepartment-wise Employee Count:")
print(department_count)

threshold = 50000
high_salary = df[df["Salary"] > threshold]

print("\nEmployees earning above", threshold)
print(high_salary)

high_salary.to_csv("high_salary_employees.csv", index=False)
department_count.to_csv("department_count.csv")

print("\nResults exported successfully!")