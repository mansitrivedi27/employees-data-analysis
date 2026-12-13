import pandas as pd

# Step 1: Load the employee dataset
df = pd.read_csv("employee.csv")

# Display first 5 records
print("Employee Dataset:")
print(df.head())

# Step 2: Display dataset information
print("\nDataset Information:")
print(df.info())

# Step 3: Calculate average salary
average_salary = df["Salary"].mean()

print("\nAverage Employee Salary:")
print(average_salary)

# Step 4: Count employees in each department
department_count = df["Department"].value_counts()

print("\nDepartment-wise Employee Count:")
print(department_count)

# Step 5: Filter employees above salary threshold
threshold = 50000

high_salary = df[df["Salary"] > threshold]

print("\nEmployees earning above", threshold)
print(high_salary)

# Step 6: Export filtered results to a new CSV
high_salary.to_csv("high_salary_employees.csv", index=False)

# Step 7: Export department count to CSV
department_count.to_csv("department_count.csv")

print("\nResults exported successfully!")
