import numpy as np
import pandas as pd

students_df = pd.DataFrame({
    "StudentID": [101, 102, 103, 104, 105, 106],
    "Name": ["Ali", "Sara", "Bilal", "Ayesha", "Hamza", "Zainab"],
    "Department": ["CS", "SE", "CS", "AI", "CS", "AI"]
})

cgpa_df = pd.DataFrame({
    "StudentID": [101, 102, 103, 104, 105, 106],
    "CGPA": [3.80, 3.20, 3.65, 3.45, 3.71, 3.45]
})

merged_df = pd.merge(students_df, cgpa_df, on="StudentID")
print("Merged Data:")
print(merged_df)

print("Average CGPA per Department:")
print(merged_df.groupby("Department")["CGPA"].mean())

print("CGPA Summary per Department:")
print(merged_df.groupby("Department")["CGPA"].agg(["mean", "max", "count"]))

merged_df["Status"] = np.where(merged_df["CGPA"] >= 3.5, "Scholarship", "Regular")
print("Merged Data with Status:")
print(merged_df)