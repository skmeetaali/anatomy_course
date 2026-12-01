import pandas as pd
import numpy as np


# Create a realistic employee dataset
data = {
"Employee_ID": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 110],

"Name": [
"Amit Sharma", "Rahul Kumar", "Dip Singh", "Priya Verma",
"Neha Khan", "Arjun Mehta", "Sara Ali", "Rohan Gupta",
"Anjali Das", "Vikas Jain", "Vikas Jain"
],

"Age": [
25, 30, np.nan, 28, 35, 42, 29, np.nan, 31, 45, 45
],

"Gender": [
"Male", "male", "M", "Female", "FEMALE",
"Male", "female", "M", "Female", "Male", "Male"
],

"City": [
"Delhi", "Delhi NCR", "Kolkata", "Mumbai", "Delhi",
"Kolkata City", "Mumbai", "Delhi", "Kolkata", "Delhi", "Delhi"
],

"Department": [
"IT", "HR", "IT", "Finance", "HR",
"IT", "Finance", "IT", "HR", "IT", "IT"
],

"Salary": [
55000, 45000, 60000, 50000, np.nan,
75000, 65000, 58000, 48000, 999999, 999999
],

"Experience": [
2, 5, 3, 4, 8, 15, 6, 4, 7, 20, 20
],

"Email": [
"amit@gmail.com",
"rahul@gmail.com",
"dip@gmail.com",
"priya@gmail.com",
"neha@gmail.com",
"arjun@gmail.com",
"sara@gmail.com",
"rohan@gmail.com",
"anjali@gmail.com",
"vikas@gmail.com",
"vikas@gmail.com"
],

"Date": [
"2025-01-10", "2025-02-15", "2025-03-12",
"2025-03-20", "2025-04-10", "2025-04-25",
"2025-05-15", "2025-06-10", "2025-07-20",
"2025-08-10", "2025-08-10"
]
}

df = pd.DataFrame(data)

print(df)


# sum of salary by department
salary_sum_by_dept = df.groupby("Department")['Salary'].sum()
print(salary_sum_by_dept)

#IT_dept = df[[df["Department"] == "IT"], ]
#print(IT_dept)

#dept_wise_employee_count
dept_wise_employee_count = df.groupby("Department")["Employee_ID"].sum()
print(dept_wise_employee_count)

#gender count
gender_count = df.groupby("Gender")["Employee_ID"].sum()
print(gender_count)

#aggregate
salary_agg_dept = df.groupby("Department")['Salary'].agg(["min","max","mean","sum"])
print(salary_agg_dept)

# value_counts()on df["City"]


# remove duplicates
print(df.duplicated())
print("sum")
print(df.duplicated().sum())

df.drop_duplicates(
    subset=["Employee_ID"]
)
"""

# rename column name
df.rename(
    columns=[
        "name"="emp_name",
        "salary"="emp_salary"
    ]
)
print(df)

# change datatype

df["Age"] = df["Age"].astype(int)
"""


df["Date"] = pd.to_datetime(df["Date"])
#extract year 
df["year"] = df["Date"].dt.year
df["Month"] = df["Date"].dt.month

# check if there are any null values
print(df.isna())

# Fillna for filling na with some value
df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Salary"] = df["Salary"].fillna(df["Salary"].mean())
print(df.isna())
print(df)

print(df["Salary"].quantile(0.75)-df["Salary"].quantile(0.25), "iqr")
print(df.describe())
q1 = df["Salary"].quantile(0.25)
q3 = df["Salary"].quantile(0.75)
iqr = q3 - q1
Lower_limit = q1 - 1.5*iqr
Upper_limit = q3 + 1.5*iqr
print(Lower_limit, Upper_limit, "yo")

print("Outliers")
for i in range(len(df.index)):
    if df["Salary"][i] > Upper_limit or df["Salary"][i] < Lower_limit:
        print(i, df["Salary"][i])
        
"""

# joining two tables
employee_info = pd.DataFrame({
    "Employee_id":[10,20,30],
    "name":["ayan","kruti","sham"]
})

salary_info = pd.DataFrame({
    "Employee_id":[10,20,30],
    "salary":[10000,20000,12000]
})

left_join = pd.merge(
    employee_info,
    salary_info,
    on="Employee_id",
    how="left"
)
print(left_join)

right_join = pd.merge(
    employee_info,
    salary_info,
    on="Employee_id",
    how="right"
)
print(right_join)

#concatenation - row wise
df1 = pd.DataFrame({
    "age":[22,20,21],
    "name":["ayan","kruti","sham"]
})
df2 = pd.DataFrame({
    "age":[25,20,31],
    "name":["parul","karan","shubh"]
})

combined = pd.concat([df1, df2], ignore_index=True) #true mean individual index are not considered
print(combined)

#concat column wise - use axis = 1
combined = pd.concat([df1, df2],  axis=True) #true mean individual index are not considered
print(combined)
"""





#==================================================================================================================





"""
# ============================================================
# COMPLETE CODE FROM CODE BOX 95 TO END
# ============================================================
 
# Code Box 95
import pandas as pd
import numpy as np
 
# Create a realistic employee dataset
data = {
    "Employee_ID": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 110],
    "Name": [
        "Amit Sharma", "Rahul Kumar", "Dip Singh", "Priya Verma",
        "Neha Khan", "Arjun Mehta", "Sara Ali", "Rohan Gupta",
        "Anjali Das", "Vikas Jain", "Vikas Jain"
    ],
    "Age": [
        25, 30, np.nan, 28, 35, 42, 29, np.nan, 31, 45, 45
    ],
    "Gender": [
        "Male", "male", "M", "Female", "FEMALE",
        "Male", "female", "M", "Female", "Male", "Male"
    ],
    "City": [
        "Delhi", "Delhi NCR", "Kolkata", "Mumbai", "Delhi",
        "Kolkata City", "Mumbai", "Delhi", "Kolkata", "Delhi", "Delhi"
    ],
    "Department": [
        "IT", "HR", "IT", "Finance", "HR",
        "IT", "Finance", "IT", "HR", "IT", "IT"
    ],
    "Salary": [
        55000, 45000, 60000, 50000, np.nan,
        75000, 65000, 58000, 48000, 999999, 999999
    ],
    "Experience": [
        2, 5, 3, 4, 8, 15, 6, 4, 7, 20, 20
    ],
    "Email": [
        "amit@gmail.com",
        "rahul@gmail.com",
        "dip@gmail.com",
        "priya@gmail.com",
        "neha@gmail.com",
        "arjun@gmail.com",
        "sara@gmail.com",
        "rohan@gmail.com",
        "anjali@gmail.com",
        "vikas@gmail.com",
        "vikas@gmail.com"
    ],
    "Date": [
        "2025-01-10", "2025-02-15", "2025-03-12",
        "2025-03-20", "2025-04-10", "2025-04-25",
        "2025-05-15", "2025-06-10", "2025-07-20",
        "2025-08-10", "2025-08-10"
    ]
}
 
df = pd.DataFrame(data)
 
print(df)
 
 
# Code Box 96
# filtering data
high_salary = df[df["Salary"] > 60000]
high_salary
 
 
# Code Box 97
df[df['Age'] > 30]
 
 
# Code Box 98
df[
    (df['Age'] > 25) |
    (df["City"] == "Delhi")
]
 
 
# Code Box 99
df.head()
 
 
# Code Box 100
df['Bonus'] = df["Salary"] * 0.2
 
 
# Code Box 101
df.head()
 
 
# Code Box 102
df['Age_after_10_years'] = df['Age'] + 10
 
 
# Code Box 103
df.head()
 
 
# Code Box 104
df['Annual_Salary'] = df['Salary'] * 12
 
 
# Code Box 105
df.head()
 
 
# Code Box 106
df['Salary'] = df['Salary'] * 1.10
 
 
# Code Box 107
df.head()
 
 
# Code Box 108
## Handling Missing Values
 
 
# Code Box 109
df.isnull()
 
 
# Code Box 110
df.isnull().sum()
 
 
# Code Box 111
df.isnull().mean() * 100
 
 
# Code Box 112
df_drop = df.dropna()
 
 
# Code Box 113
df_drop.isnull().sum()
 
 
# Code Box 114
df_drop_age = df.dropna(subset=['Age'])
 
 
# Code Box 115
df_drop_age
 
 
# Code Box 116
df['Age']
 
 
# Code Box 120
df.head()
 
 
# Code Box 121
df['Salary'] = df['Salary'].fillna(df['Salary'].median())
 
 
# Code Box 122
df['Salary']
 
 
# Code Box 117
df['Age'] = df['Age'].fillna(df['Age'].mean())
 
 
# Code Box 119
round(df['Age'], 0)
 
 
# Code Box 123
df_forward_filled = df.ffill()
 
 
# Code Box 124
df_forward_filled
 
 
# Code Box 125
df_backward_filled = df.bfill()
 
df_backward_filled
 
 
# Code Box 129
## Sorting values
 
df_sorted = df.sort_values(by='Experience')
 
df_sorted
 
 
# Code Box 132
df_1 = df.sort_values(
    ['Department', 'Salary'],
    ascending=[True, True]
)
 
 
# Code Box 133
df_1
 
 
# Code Box 134
## Group by
 
 
# Code Box 137
result = df.groupby('Department')["Salary"].mean()
 
 
# Code Box 138
result
 
 
# Code Box 140
df[df['Department'] == 'IT']
 
 
# Code Box 144
resultss = df.groupby('Gender')['Employee_ID'].count()
 
 
# Code Box 145
resultss
 
 
# Code Box 146
resultsss = df.groupby('Department')['Salary'].agg(
    ['mean', 'sum', 'max', 'min']
)
 
 
# Code Box 147
resultsss
 
 
# Code Box 148
## merge/ Join
 
employee_info = pd.DataFrame({
    "Employee_ID": [101, 102, 103, 104, 105],
    "Name": ["Alice", "Bob", "Charlie", "David", "Eve"]
})
 
salary_info = pd.DataFrame({
    "Employee_ID": [101, 102, 103, 104, 105],
    "Salary": [55000, 45000, 60000, 50000, 70000]
})
 
 
# Code Box 149
merged = pd.merge(
    employee_info,
    salary_info,
    on='Employee_ID',
    how='inner'
)
 
 
# Code Box 150
merged
 
 
# Code Box 155
right_join = pd.merge(
    employee_info,
    salary_info,
    on='Employee_ID',
    how='outer'
)
 
 
# Code Box 156
right_join
 
 
# Code Box 159
## concatenation
 
df1 = pd.DataFrame({
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [25, 30, 35]
})
 
df2 = pd.DataFrame({
    'Name': ['David', 'Eva', 'Frank'],
    'Age': [40, 45, 50]
})
 
# row-wise concatenation
concatenated = pd.concat(
    [df1, df2],
    ignore_index=True
)
 
# column-wise concatenation
result = pd.concat(
    [df1, df2],
    axis=1
)
 
 
# Code Box 160
result
 
 
# Code Box 158
concatenated
 
 
# Code Box 163
## values_count()
 
df['City'].value_counts()
 
df['Department'].value_counts()
 
 
# Code Box 162
df.head()
 
 
# Code Box 164
## remove duplicates
 
df.duplicated()
 
 
# Code Box 166
df.duplicated().sum()
 
 
# Code Box 167
df.drop_duplicates(
    subset=['Employee_ID']
)
 
 
# Code Box 168
df.rename(
    columns={
        "Name": "Employee_Name",
        "Salary": "Monthly_Salary"
    }
)
 
 
# Code Box 169
df.dtypes
 
 
# Code Box 170
df['Date'] = pd.to_datetime(df["Date"])
 
 
# Code Box 171
df.dtypes
 
 
# Code Box 172
df['Age'] = df['Age'].astype(int)
 
 
# Code Box 173
df.dtypes
 
 
# Code Box 179
df['Year'] = df['Date'].dt.year
 
df['Month_name'] = df['Date'].dt.month_name()
 
 
# Code Box 180
df.head()
 
 
# Code Box 181
df['Day_name'] = df['Date'].dt.day_name()
 
 
# Code Box 182
df.head()
 
 
# Code Box 185
df['Name_upper'] = df['Name'].str.lower()
 
 
# Code Box 186
df.head()
 
 
# Code Box 187
df.to_csv(
    'final_cleaned_data.csv',
    index=False
)
 
 
# Code Box 188
import os
 
 
# Code Box 189
os.getcwd()
"""
