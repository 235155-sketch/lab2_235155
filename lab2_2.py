import pandas as pd

employees_data = {
    "Name": ["Ali", "Sara", "Bilal", "Ayesha", "Hamza", "Zainab", "Usman", "Hina"],
    "Department": ["IT", "HR", "IT", "AI", "IT", "Fin", "SE", "IT"],
    "Salary": [65000, 52000, 72000, 59000, 58000, 61000, 55000, 68000],
    "YearsExperience": [4, 2, 6, 3, 2, 5, 3, 5]
}

df_emp = pd.DataFrame(employees_data)

print("Selected rows (loc):")
print(df_emp.loc[[2, 4], ["Name", "Salary"]])

print("First 4 rows and first 2 columns (iloc):")
print(df_emp.iloc[0:4, 0:2])

print("High earners (Salary > 60000):")
print(df_emp[df_emp["Salary"] > 60000])

print("IT staff with >3 years experience:")
print(df_emp[(df_emp["Department"] == "IT") & (df_emp["YearsExperience"] > 3)])