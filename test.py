import pandas as pd

employees_df = pd.read_csv("employees.csv")
managers_df = pd.read_csv("managers.csv")

#Merge both DataFrames on manager_id and display employee name, manager name, employee city and manager city
merge_df = pd.merge(employees_df,managers_df, on = "manager_id")
print(merge_df)

#employees whose city differs from managers city
result = merge_df[merge_df["city_x"] != merge_df["city_y"]]
print(result[["employee_name","city_x","manager_name","city_y"]])

#Calculate employee count and average salary department-wise
result = employees_df.groupby("department")["salary_inr"].agg(["mean","count"])
print(result)

#Find the highest-paid employee in each department.
#result = employees_df[employees_df.groupby("department")["salary_inr"].idxmax()]
result = employees_df.loc[
    employees_df.groupby("department")["salary_inr"].idxmax()
]
print(result)

#Calculate the number of employees reporting to each manager.
print(
    merge_df.groupby("manager_name")["employee_name"].count()
)

#Find maximum salary from department = IT
print(
    employees_df.groupby("department")["salary_inr"].max()
)

#Find average salary for all departments
print(
    employees_df.groupby("department")["salary_inr"].mean()
)

#Display managers with salary more than the department average
#transform("mean") → repeats the department average for every row, making comparison possible.
dept_avg = managers_df.groupby("department")["salary_inr"].transform("mean")
result_df = managers_df[
    managers_df["salary_inr"] > dept_avg
]
print(result_df)

#Display "Emp id, emp name, manager id, manager name" by joining/merging the 2 datasets.
print(merge_df[["employee_id","manager_id","employee_name","manager_name"]])

#Find the manager who has the maximum number of employees reporting to them.
report_count = merge_df.groupby("manager_name")["employee_id"].count()
print(
    report_count
)
