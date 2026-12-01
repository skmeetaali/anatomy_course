
# ============================================================
#                 PANDAS LIBRARY - COMPLETE CODE
# ============================================================
 
import pandas as pd
import seaborn as sns
 
 
# ============================================================
# 1. SERIES
# ============================================================
 
# Create a Series
marks = pd.Series([78, 85, 92, 67, 88])
 
print("Series:")
print(marks)
 
 
# Series with custom index
marks = pd.Series(
    [78, 85, 92, 67, 88],
    index=["A", "B", "C", "D", "E"]
)
 
print("\nSeries with Custom Index:")
print(marks)
 
 
# Access Series elements
print("\nValue at index A:")
print(marks["A"])
 
print("\nValue at index C:")
print(marks["C"])
 
 
# Positional indexing
print("\nFirst value using iloc:")
print(marks.iloc[0])
 
print("\nThird value using iloc:")
print(marks.iloc[2])
 
 
# Series operations
print("\nSum:")
print(marks.sum())
 
print("\nMean:")
print(marks.mean())
 
print("\nMaximum:")
print(marks.max())
 
print("\nMinimum:")
print(marks.min())
 
print("\nMedian:")
print(marks.median())
 
 
# Filtering Series
print("\nMarks greater than 80:")
print(marks[marks > 80])
 
 
# ============================================================
# 2. DATAFRAME
# ============================================================
 
# Create a DataFrame using dictionary
data = {
    "Name": ["Aamir", "Rahul", "Sara", "Priya"],
    "Age": [22, 21, 23, 22],
    "Marks": [85, 78, 92, 88]
}
 
df = pd.DataFrame(data)
 
print("\nDataFrame:")
print(df)
 
 
# ============================================================
# 3. VIEWING DATA
# ============================================================
 
print("\nFirst 5 rows:")
print(df.head())
 
print("\nFirst 2 rows:")
print(df.head(2))
 
print("\nLast 5 rows:")
print(df.tail())
 
print("\nLast 2 rows:")
print(df.tail(2))
 
 
# ============================================================
# 4. DATAFRAME INFORMATION
# ============================================================
 
print("\nShape:")
print(df.shape)
 
print("\nColumns:")
print(df.columns)
 
print("\nData Types:")
print(df.dtypes)
 
print("\nInformation:")
df.info()
 
print("\nStatistical Summary:")
print(df.describe())
 
 
# ============================================================
# 5. SELECTING COLUMNS
# ============================================================
 
# Select one column
print("\nName column:")
print(df["Name"])
 
print("\nMarks column:")
print(df["Marks"])
 
 
# Select multiple columns
print("\nName and Marks:")
print(df[["Name", "Marks"]])
 
print("\nAge and Marks:")
print(df[["Age", "Marks"]])
 
 
# ============================================================
# 6. SELECTING ROWS USING iloc
# ============================================================
 
print("\nFirst row:")
print(df.iloc[0])
 
print("\nSecond row:")
print(df.iloc[1])
 
print("\nFirst three rows:")
print(df.iloc[0:3])
 
 
# Specific row and column
print("\nValue at row 0, column 2:")
print(df.iloc[0, 2])
 
 
# ============================================================
# 7. SELECTING ROWS USING loc
# ============================================================
 
print("\nFirst row using loc:")
print(df.loc[0])
 
print("\nName of first student:")
print(df.loc[0, "Name"])
 
print("\nFirst three rows - Name and Marks:")
print(df.loc[0:2, ["Name", "Marks"]])
 
 
# ============================================================
# 8. READING CSV FILE
# ============================================================
 
# Read a CSV file
# Replace "students.csv" with your actual file path
 
# df_csv = pd.read_csv("students.csv")
 
# print("\nCSV Data:")
# print(df_csv)
 
# First rows
# print(df_csv.head())
 
# Last rows
# print(df_csv.tail())
 
# Shape
# print(df_csv.shape)
 
# Columns
# print(df_csv.columns)
 
# Data types
# print(df_csv.dtypes)
 
# Information
# df_csv.info()
 
# Statistical summary
# print(df_csv.describe())
 
 
# Example of Windows path:
# df_csv = pd.read_csv(
#     r"C:\Users\Student\Downloads\students.csv"
# )
 
 
# ============================================================
# 9. BASIC FILTERING
# ============================================================
 
# Marks greater than 80
print("\nStudents with marks greater than 80:")
print(df[df["Marks"] > 80])
 
 
# Marks greater than or equal to 80
print("\nStudents with marks >= 80:")
print(df[df["Marks"] >= 80])
 
 
# Marks less than 80
print("\nStudents with marks < 80:")
print(df[df["Marks"] < 80])
 
 
# Exact match
print("\nStudents aged 22:")
print(df[df["Age"] == 22])
 
 
# ============================================================
# 10. MULTIPLE CONDITIONS
# ============================================================
 
# AND condition
print("\nAge > 21 AND Marks > 80:")
print(
    df[
        (df["Age"] > 21) &
        (df["Marks"] > 80)
    ]
)
 
 
# OR condition
print("\nMarks > 90 OR Age == 21:")
print(
    df[
        (df["Marks"] > 90) |
        (df["Age"] == 21)
    ]
)
 
 
# ============================================================
# 11. FILTERING USING isin()
# ============================================================
 
print("\nStudents aged 21 or 23:")
print(
    df[df["Age"].isin([21, 23])]
)
 
 
# ============================================================
# 12. FILTERING + SELECTING COLUMNS
# ============================================================
 
print("\nNames and Marks of students scoring above 80:")
 
print(
    df.loc[
        df["Marks"] > 80,
        ["Name", "Marks"]
    ]
)
 
 
# ============================================================
# 13. PRACTICAL DATAFRAME
# ============================================================
 
data = {
    "Name": [
        "Aamir", "Rahul", "Sara", "Priya",
        "John", "Neha", "Ali", "Riya"
    ],
 
    "Age": [
        22, 21, 23, 22,
        24, 21, 23, 22
    ],
 
    "Marks": [
        85, 78, 92, 88,
        65, 95, 72, 81
    ],
 
    "City": [
        "Delhi", "Aligarh", "Delhi", "Noida",
        "Delhi", "Aligarh", "Noida", "Delhi"
    ]
}
 
df = pd.DataFrame(data)
 
print("\nPractical DataFrame:")
print(df)
 
 
# First 5 rows
print("\nFirst 5 rows:")
print(df.head())
 
 
# Name and Marks
print("\nName and Marks:")
print(df[["Name", "Marks"]])
 
 
# Students scoring more than 80
print("\nStudents scoring more than 80:")
print(df[df["Marks"] > 80])
 
 
# Students from Delhi
print("\nStudents from Delhi:")
print(df[df["City"] == "Delhi"])
 
 
# Age > 21 AND Marks >= 80
print("\nAge > 21 AND Marks >= 80:")
print(
    df[
        (df["Age"] > 21) &
        (df["Marks"] >= 80)
    ]
)
 
 
# Name, City and Marks for students scoring above 85
print("\nStudents scoring above 85:")
print(
    df.loc[
        df["Marks"] > 85,
        ["Name", "City", "Marks"]
    ]
)
 
 
# Students from Delhi or Aligarh
print("\nStudents from Delhi or Aligarh:")
print(
    df[df["City"].isin(["Delhi", "Aligarh"])]
)
 
 
# ============================================================
# 14. SEABORN TIPS DATASET
# ============================================================
 
tips = sns.load_dataset("tips")
 
print("\nTips Dataset:")
print(tips)
 
 
# First 5 rows
print("\nFirst 5 rows:")
print(tips.head())
 
 
# First 10 rows
print("\nFirst 10 rows:")
print(tips.head(10))
 
 
# Last 5 rows
print("\nLast 5 rows:")
print(tips.tail())
 
 
# Shape
print("\nShape:")
print(tips.shape)
 
 
# Columns
print("\nColumns:")
print(tips.columns)
 
 
# Data Types
print("\nData Types:")
print(tips.dtypes)
 
 
# Information
print("\nInformation:")
tips.info()
 
 
# Statistical summary
print("\nStatistical Summary:")
print(tips.describe())
 
 
# ============================================================
# 15. SELECTING COLUMNS FROM TIPS
# ============================================================
 
# Single column
print("\nTotal Bill:")
print(tips["total_bill"])
 
 
# Multiple columns
print("\nTotal Bill, Tip and Day:")
print(
    tips[
        ["total_bill", "tip", "day"]
    ]
)
 
 
# ============================================================
# 16. FILTERING TIPS DATASET
# ============================================================
 
# Total bill greater than 30
print("\nBills greater than 30:")
print(
    tips[tips["total_bill"] > 30]
)
 
 
# Tip greater than 5
print("\nTips greater than 5:")
print(
    tips[tips["tip"] > 5]
)
 
 
# Sunday records
print("\nSunday records:")
print(
    tips[tips["day"] == "Sun"]
)
 
 
# ============================================================
# 17. MULTIPLE CONDITIONS ON TIPS
# ============================================================
 
# Lunch AND total bill > 20
print("\nLunch records with total bill > 20:")
 
print(
    tips[
        (tips["time"] == "Lunch") &
        (tips["total_bill"] > 20)
    ]
)
 
 
# Total bill > 30 AND tip > 5
print("\nTotal bill > 30 AND tip > 5:")
 
print(
    tips[
        (tips["total_bill"] > 30) &
        (tips["tip"] > 5)
    ]
)
 
 
# Saturday OR Sunday
print("\nSaturday or Sunday records:")
 
print(
    tips[
        tips["day"].isin(["Sat", "Sun"])
    ]
)
 
 
# ============================================================
# 18. FILTERING + SELECTING SPECIFIC COLUMNS
# ============================================================
 
print("\nBills > 30 with selected columns:")
 
print(
    tips.loc[
        tips["total_bill"] > 30,
        ["total_bill", "tip", "day"]
    ]
)
 
 
# Lunch records with selected columns
print("\nLunch records:")
 
print(
    tips.loc[
        tips["time"] == "Lunch",
        ["total_bill", "tip", "day", "time"]
    ]
)
 
 
# ============================================================
# 19. QUICK PRACTICE COMMANDS
# ============================================================
 
# Select Marks column
df["Marks"]
 
# Select Name and Marks
df[["Name", "Marks"]]
 
# First three rows
df.iloc[:3]
 
# Third row
df.iloc[2]
 
# Marks greater than 75
df[df["Marks"] > 75]
 
# Marks between 70 and 90
df[
    (df["Marks"] >= 70) &
    (df["Marks"] <= 90)
]
 
# Students from Delhi
df[df["City"] == "Delhi"]
 
# Students from Delhi or Noida
df[df["City"].isin(["Delhi", "Noida"])]
 
# Students aged 22
df[df["Age"] == 22]
 
# Students aged 22 with marks > 80
df[
    (df["Age"] == 22) &
    (df["Marks"] > 80)
]
 
# Selected columns after filtering
df.loc[
    df["Marks"] > 80,
    ["Name", "Marks", "City"]
]