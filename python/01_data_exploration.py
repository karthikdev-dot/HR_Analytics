
import pandas as pd
import numpy as np

# ==========================================
# 1. LOAD DATASET
# ==========================================

df = pd.read_csv("dataset/WA_Fn-UseC_-HR-Employee-Attrition.csv")

print("\n========== DATASET LOADED SUCCESSFULLY ==========")


# ==========================================
# 2. DISPLAY FIRST AND LAST RECORDS
# ==========================================

print("\n========== FIRST 5 RECORDS ==========")
print(df.head())

print("\n========== LAST 5 RECORDS ==========")
print(df.tail())


# ==========================================
# 3. DATASET DIMENSIONS
# ==========================================

print("\n========== DATASET SHAPE ==========")
print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])


# ==========================================
# 4. COLUMN NAMES
# ==========================================

print("\n========== COLUMN NAMES ==========")
print(df.columns.tolist())


# ==========================================
# 5. DATASET INFORMATION
# ==========================================

print("\n========== DATASET INFORMATION ==========")
df.info()


# ==========================================
# 6. DATA TYPES
# ==========================================

print("\n========== DATA TYPES ==========")
print(df.dtypes)


# ==========================================
# 7. STATISTICAL SUMMARY
# ==========================================

print("\n========== NUMERICAL SUMMARY ==========")
print(df.describe())

print("\n========== CATEGORICAL SUMMARY ==========")
df.describe(include="str")


# ==========================================
# 8. CHECK MISSING VALUES
# ==========================================

print("\n========== MISSING VALUES ==========")

missing_values = df.isnull().sum()

print(missing_values)

print("\nTotal Missing Values:", df.isnull().sum().sum())


# ==========================================
# 9. CHECK DUPLICATE RECORDS
# ==========================================

print("\n========== DUPLICATE RECORDS ==========")

duplicates = df.duplicated().sum()

print("Total Duplicate Rows:", duplicates)


# ==========================================
# 10. CHECK UNIQUE VALUES
# ==========================================

print("\n========== UNIQUE VALUES ==========")

for column in df.columns:
    print(column, ":", df[column].nunique())


# ==========================================
# 11. CHECK CATEGORICAL VALUE COUNTS
# ==========================================

print("\n========== CATEGORICAL VALUE COUNTS ==========")

categorical_columns = df.select_dtypes(include="str").columns

for column in categorical_columns:
    print("\nColumn:", column)
    print(df[column].value_counts())


# ==========================================
# 12. CHECK NUMERICAL COLUMNS
# ==========================================

print("\n========== NUMERICAL COLUMNS ==========")

numerical_columns = df.select_dtypes(include=np.number).columns

print(numerical_columns.tolist())


# ==========================================
# 13. CHECK EMPLOYEE ATTRITION
# ==========================================

print("\n========== EMPLOYEE ATTRITION ==========")

print(df["Attrition"].value_counts())

print("\nAttrition Percentage:")

print(df["Attrition"].value_counts(normalize=True) * 100)


# ==========================================
# 14. CHECK DATASET MEMORY USAGE
# ==========================================

print("\n========== MEMORY USAGE ==========")

print("Memory Used:", df.memory_usage(deep=True).sum(), "bytes")


# ==========================================
# 15. FINAL DATASET SUMMARY
# ==========================================

print("\n========== FINAL SUMMARY ==========")

print("Total Employees:", len(df))
print("Total Columns:", len(df.columns))
print("Missing Values:", df.isnull().sum().sum())
print("Duplicate Records:", df.duplicated().sum())

print("\n========== DATA EXPLORATION COMPLETED ==========")