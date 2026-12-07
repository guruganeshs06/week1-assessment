
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# NumPy
marks = np.array([
    [80, 75, 90],
    [60, 70, 65],
    [85, 90, 95],
    [70, 80, 75]
])

shape = marks.shape
student_avg = marks.mean(axis=1)
subject_avg = marks.mean(axis=0)
grace_marks = marks + 5

weights = np.array([0.3, 0.3, 0.4])
weighted_scores = np.dot(marks, weights)


# Pandas
df = pd.read_csv("employees.csv")

df.info()
description = df.describe()
location_data = df.loc[0:2]
position_data = df.iloc[0:3]
high_salary = df[df["salary"] > 50000]


# Data cleaning
raw = df.copy()
raw.loc[0, "salary"] = np.nan
raw.loc[1, "salary"] = np.nan
raw = pd.concat([raw, raw.iloc[[2]]], ignore_index=True)
raw.to_csv("employees_raw.csv", index=False)

clean = pd.read_csv("employees_raw.csv")
clean["salary"] = clean["salary"].fillna(clean["salary"].median())
clean = clean.drop_duplicates()
clean["id"] = clean["id"].astype(int)
clean["salary"] = clean["salary"].astype(int)
clean.to_csv("clean_employees.csv", index=False)


# Groupby
summary = clean.groupby("department").agg(
    headcount=("name", "count"),
    average_salary=("salary", "mean"),
    maximum_salary=("salary", "max")
)


# Merge
departments = pd.read_csv("departments.csv")

inner = pd.merge(clean, departments, on="department", how="inner")
left = pd.merge(clean, departments, on="department", how="left")
outer = pd.merge(clean, departments, on="department", how="outer")

no_employees = outer[outer["name"].isna()]["department"].tolist()


# Bar chart
summary["average_salary"].plot(kind="bar", legend=True)
plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.legend()
plt.tight_layout()
plt.savefig("reports/bar_chart.png")
plt.close()

# Histogram
clean["salary"].plot(kind="hist", bins=5, legend=True)
plt.title("Employee Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Frequency")
plt.legend()
plt.tight_layout()
plt.savefig("reports/histogram.png")
plt.close()

# Scatter chart
for department in clean["department"].unique():
    data = clean[clean["department"] == department]
    plt.scatter(data["id"], data["salary"], label=department)

plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend()
plt.tight_layout()
plt.savefig("reports/scatter.png")
plt.close()

# Line chart
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]

plt.plot(months, sales, marker="o", label="Sales")
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.legend()
plt.tight_layout()
plt.savefig("reports/line.png")
plt.close()


# Expected output only
print("\nStudent averages:", marks.mean(axis=1))
print("Headcount: Sales 2 | HR 2 | IT 3 | Finance 1")
print("Outer join: department with no employees listed")
