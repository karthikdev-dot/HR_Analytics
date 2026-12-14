
import pandas as pd
from pathlib import Path

# ==========================================
# 1. LOAD DATASET
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "dataset" / "WA_Fn-UseC_-HR-Employee-Attrition.csv"

OUTPUT_FILE = BASE_DIR / "dataset" / "HR_Analytics_Cleaned.csv"

df = pd.read_csv(INPUT_FILE)

print("\n========== DATASET LOADED ==========")
print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])


# ==========================================
# 2. CHECK MISSING VALUES
# ==========================================

print("\n========== MISSING VALUES ==========")

print(df.isnull().sum())

print("Total Missing Values:", df.isnull().sum().sum())


# ==========================================
# 3. CHECK DUPLICATE RECORDS
# ==========================================

print("\n========== DUPLICATE RECORDS ==========")

print("Before Cleaning:", df.duplicated().sum())

df = df.drop_duplicates()

print("After Cleaning:", df.duplicated().sum())


# ==========================================
# 4. REMOVE UNNECESSARY COLUMNS
# ==========================================

print("\n========== REMOVING UNNECESSARY COLUMNS ==========")

unnecessary_columns = [
    "EmployeeCount",
    "Over18",
    "StandardHours"
]

# Remove only columns that exist

unnecessary_columns = [
    column for column in unnecessary_columns
    if column in df.columns
]

df = df.drop(columns=unnecessary_columns)

print("Removed Columns:", unnecessary_columns)


# ==========================================
# 5. HANDLE MISSING VALUES
# ==========================================

print("\n========== HANDLING MISSING VALUES ==========")

# Select numerical columns

numerical_columns = df.select_dtypes(include="number").columns

# Select categorical columns

categorical_columns = df.select_dtypes(include=["str", "object"]).columns

# Fill numerical missing values with median

for column in numerical_columns:

    if df[column].isnull().sum() > 0:

        df[column] = df[column].fillna(df[column].median())


# Fill categorical missing values with mode

for column in categorical_columns:

    if df[column].isnull().sum() > 0:

        mode_value = df[column].mode()

        if not mode_value.empty:

            df[column] = df[column].fillna(mode_value[0])


print("Missing Values After Cleaning:", df.isnull().sum().sum())


# ==========================================
# 6. REMOVE EXTRA SPACES
# ==========================================

print("\n========== REMOVING EXTRA SPACES ==========")

categorical_columns = df.select_dtypes(include=["str", "object"]).columns

for column in categorical_columns:

    df[column] = df[column].str.strip()


# ==========================================
# 7. CHECK UNIQUE VALUES
# ==========================================

print("\n========== UNIQUE VALUES ==========")

for column in categorical_columns:

    print("\nColumn:", column)

    print(df[column].unique())


# ==========================================
# 8. CHECK DATA TYPES
# ==========================================

print("\n========== DATA TYPES ==========")

print(df.dtypes)


# ==========================================
# 9. CHECK EMPLOYEE NUMBER
# ==========================================

print("\n========== EMPLOYEE NUMBER VALIDATION ==========")

print("Total Employees:", len(df))

print("Unique Employee Numbers:", df["EmployeeNumber"].nunique())

print(
    "Duplicate Employee Numbers:",
    df["EmployeeNumber"].duplicated().sum()
)


# ==========================================
# 10. AGE VALIDATION
# ==========================================

print("\n========== AGE VALIDATION ==========")

print("Minimum Age:", df["Age"].min())

print("Maximum Age:", df["Age"].max())

print(
    "Invalid Age Records:",
    ((df["Age"] < 18) | (df["Age"] > 60)).sum()
)


# ==========================================
# 11. ATTRITION VALIDATION
# ==========================================

print("\n========== ATTRITION VALIDATION ==========")

print(df["Attrition"].value_counts())

print(
    "Invalid Attrition Values:",
    (~df["Attrition"].isin(["Yes", "No"])).sum()
)


# ==========================================
# 12. FINAL DATASET VALIDATION
# ==========================================

print("\n========== FINAL VALIDATION ==========")

print("Total Rows:", df.shape[0])

print("Total Columns:", df.shape[1])

print("Missing Values:", df.isnull().sum().sum())

print("Duplicate Records:", df.duplicated().sum())


# ==========================================
# 13. EXPORT CLEANED DATASET
# ==========================================

df.to_csv(OUTPUT_FILE, index=False)

print("\n========== EXPORT SUCCESSFUL ==========")

print("Cleaned Dataset Saved At:")

print(OUTPUT_FILE)

print("\n========== DATA CLEANING COMPLETED ==========")
