import pandas as pd
import numpy as np
messy_data = {
" Employee Name ": [
    " Amit Sharma ",
    "Rahul Kumar",
    "Dip Singh",
    "Dip Singh"
],
"Age": [
    "25",
    "30",
    "unknown",
    "30"
],
"City": [
    " Delhi ",
    "delhi ncr",
    "Kolkata City",
    "Kolkata City"
],
"Gender": [
    "Male",
    "M",
    "male",
    "male"
],
"Salary": [
    50000,
    60000,
    55000,
    999999
],
"Email": [
    "amit@gmail.com",
    "rahul@gmail.com",
    "wrong-email",
    "wrong-email"
]
}

# clean text data


# dirty df phone number
dirty_df = pd.DataFrame(messy_data)
#dirty_df["ph_number"] = ["+91 1234567892", "0 85236974120", "5698741236"]
print(dirty_df)

print(dirty_df.isna())

# handling outliers
salary = pd.DataFrame([10,20,30,40,50,60,10000])
print(np.mean(salary))      # distorted mean
print(np.median(salary))    # median is not affecteed because of outlier

# how to find outliers?
# using IQR
print(salary.describe())    # 
q1 = salary.quantile(0.25, numeric_only=True, axis=0)
q3 = salary.quantile(0.75, numeric_only=True)
iqr = q3 - q1 #IQR formula
print(q1, q3)
print(iqr)


#-----------------------------------------------------------------------------------------------------------

# ============================================================
# FROM messy_data TO THE END OF THE NOTEBOOK
# ============================================================
 
messy_data = {
    " Employee Name ": [
        " Amit Sharma ",
        "Rahul Kumar",
        "Dip Singh",
        "Dip Singh"
    ],
    "Age": [
        "25",
        "30",
        "unknown",
        "30"
    ],
    "City": [
        " Delhi ",
        "delhi ncr",
        "Kolkata City",
        "Kolkata City"
    ],
    "Gender": [
        "Male",
        "M",
        "male",
        "male"
    ],
    "Salary": [
        50000,
        60000,
        55000,
        55000
    ],
    "Email": [
        "amit@gmail.com",
        "rahul@gmail.com",
        "wrong-email",
        "wrong-email"
    ]
}
 
dirty_df = pd.DataFrame(messy_data)
 
print(dirty_df)
 
 
# ============================================================
# Check missing values
# ============================================================
 
dirty_df.isnull().sum()
 
 
dirty_df.dropna()
 
 
# ============================================================
# Check data types
# ============================================================
 
dirty_df.dtypes
 
 
# Convert Age to numeric
# Invalid values such as "unknown" become NaN
 
dirty_df["Age"] = pd.to_numeric(
    dirty_df["Age"],
    errors="coerce"
)
 
 
dirty_df.dtypes
 
 
# Fill missing Age values with median
 
dirty_df["Age"] = dirty_df["Age"].fillna(
    dirty_df["Age"].median()
)
 
 
dirty_df.head()
 
 
# ============================================================
# Check duplicate rows
# ============================================================
 
dirty_df.duplicated().sum()
 
 
# Remove duplicate rows
 
dirty_df = dirty_df.drop_duplicates()
 
 
dirty_df
 
 
# ============================================================
# Clean column names
# ============================================================
 
dirty_df.columns = (
    dirty_df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)
 
 
dirty_df.columns
 
 
dirty_df
 
 
# ============================================================
# Remove extra spaces from employee names
# ============================================================
 
dirty_df["employee_name"] = (
    dirty_df["employee_name"]
    .str.strip()
)
 
 
dirty_df
 
 
# ============================================================
# Clean city names
# ============================================================
 
dirty_df["city"] = (
    dirty_df["city"]
    .str.lower()
    .str.strip()
)
 
 
dirty_df
 
 
# Standardize city names
 
dirty_df["city"] = dirty_df["city"].replace({
    "delhi ncr": "delhi",
    "kolkata city": "kolkata"
})
 
 
dirty_df
 
 
# ============================================================
# Standardize Gender
# ============================================================
 
dirty_df["gender"] = dirty_df["gender"].replace({
    "Male": "M",
    "male": "M"
})
 
 
dirty_df
 
 
# ============================================================
# Add phone number column
# ============================================================
 
dirty_df["phone_no"] = [
    "+91-98765-43210",
    "98765 43212",
    "(98765)43211"
]
 
 
dirty_df.dtypes
 
 
dirty_df
 
 
# ============================================================
# Clean phone numbers
# Remove all characters except numbers
# ============================================================
 
dirty_df["phone_no"] = dirty_df["phone_no"].str.replace(
    r"[^0-9]",
    "",
    regex=True
)
 
 
dirty_df
 
 
# ============================================================
# Outlier detection
# ============================================================
 
salary = (30, 40, 50, 45, 70, 85, 90, 1000)
 
 
import numpy as np
 
 
# Mean
 
np.mean(salary)
 
 
# Median
 
np.median(salary)
 
 
# Mean using basic Python
 
sum(salary) / len(salary)
 
 
# IQR
 
iqr = q3 - q1
 
 
# ============================================================
# Existing employee dataframe
# ============================================================
 
df.head()
 
 
# Fill missing salary with median
 
df["Salary"] = df["Salary"].fillna(
    df["Salary"].median()
)
 
 
df.head()
 
 
# Check missing values
 
df.isnull().sum()
 
 
# Check salary values
 
df["Salary"]
 
 
# ============================================================
# Calculate Q1 and Q3
# ============================================================
 
Q1 = df["Salary"].quantile(0.25)
 
Q3 = df["Salary"].quantile(0.75)
 
 
print(Q1, Q3)
 
 
# ============================================================
# Calculate IQR
# ============================================================
 
IQR = Q3 - Q1
 
 
# ============================================================
# Calculate lower and upper limits
# ============================================================
 
lower_limit = Q1 - 1.5 * IQR
 
upper_limit = Q3 + 1.5 * IQR
 
 
print(lower_limit, upper_limit)
 
 
# Display salary values
 
df["Salary"]