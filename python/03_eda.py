

import pandas as pd
from pathlib import Path

# ==========================================
# 1. LOAD CLEANED DATASET
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "dataset" / "HR_Analytics_Cleaned.csv"

df = pd.read_csv(INPUT_FILE)

print("\n========== DATASET LOADED ==========")

print("Total Employees:", df.shape[0])
print("Total Columns:", df.shape[1])


# ==========================================
# 2. OVERALL ATTRITION ANALYSIS
# ==========================================

print("\n========== OVERALL ATTRITION ANALYSIS ==========")

attrition_count = df["Attrition"].value_counts()

print("\nAttrition Count:")
print(attrition_count)

attrition_percentage = df["Attrition"].value_counts(normalize=True) * 100

print("\nAttrition Percentage:")
print(attrition_percentage)

attrition_rate = (df["Attrition"] == "Yes").mean() * 100

print("\nOverall Attrition Rate:", round(attrition_rate, 2), "%")


# ==========================================
# 3. DEPARTMENT-WISE ATTRITION
# ==========================================

print("\n========== DEPARTMENT-WISE ATTRITION ==========")

department_analysis = df.groupby("Department").agg(

    Total_Employees=("EmployeeNumber", "count"),

    Employees_Left=("Attrition", lambda x: (x == "Yes").sum())

)

department_analysis["Attrition_Rate"] = (

    department_analysis["Employees_Left"] /

    department_analysis["Total_Employees"] * 100

)

department_analysis = department_analysis.sort_values(

    by="Attrition_Rate",

    ascending=False

)

print(department_analysis)


# ==========================================
# 4. AGE GROUP-WISE ATTRITION
# ==========================================

print("\n========== AGE GROUP-WISE ATTRITION ==========")

df["Age_Group"] = pd.cut(

    df["Age"],

    bins=[17, 25, 35, 45, 55, 60],

    labels=["18-25", "26-35", "36-45", "46-55", "56-60"]

)

age_analysis = df.groupby("Age_Group", observed=True).agg(

    Total_Employees=("EmployeeNumber", "count"),

    Employees_Left=("Attrition", lambda x: (x == "Yes").sum())

)

age_analysis["Attrition_Rate"] = (

    age_analysis["Employees_Left"] /

    age_analysis["Total_Employees"] * 100

)

print(age_analysis)


# ==========================================
# 5. OVERTIME VS ATTRITION
# ==========================================

print("\n========== OVERTIME VS ATTRITION ==========")

overtime_analysis = df.groupby("OverTime").agg(

    Total_Employees=("EmployeeNumber", "count"),

    Employees_Left=("Attrition", lambda x: (x == "Yes").sum())

)

overtime_analysis["Attrition_Rate"] = (

    overtime_analysis["Employees_Left"] /

    overtime_analysis["Total_Employees"] * 100

)

print(overtime_analysis)


# ==========================================
# 6. MONTHLY INCOME VS ATTRITION
# ==========================================

print("\n========== MONTHLY INCOME VS ATTRITION ==========")

income_analysis = df.groupby("Attrition").agg(

    Average_Income=("MonthlyIncome", "mean"),

    Minimum_Income=("MonthlyIncome", "min"),

    Maximum_Income=("MonthlyIncome", "max")

)

print(income_analysis)


# ==========================================
# 7. JOB SATISFACTION VS ATTRITION
# ==========================================

print("\n========== JOB SATISFACTION VS ATTRITION ==========")

satisfaction_analysis = df.groupby("JobSatisfaction").agg(

    Total_Employees=("EmployeeNumber", "count"),

    Employees_Left=("Attrition", lambda x: (x == "Yes").sum())

)

satisfaction_analysis["Attrition_Rate"] = (

    satisfaction_analysis["Employees_Left"] /

    satisfaction_analysis["Total_Employees"] * 100

)

print(satisfaction_analysis)


# ==========================================
# 8. JOB ROLE-WISE ATTRITION
# ==========================================

print("\n========== JOB ROLE-WISE ATTRITION ==========")

jobrole_analysis = df.groupby("JobRole").agg(

    Total_Employees=("EmployeeNumber", "count"),

    Employees_Left=("Attrition", lambda x: (x == "Yes").sum())

)

jobrole_analysis["Attrition_Rate"] = (

    jobrole_analysis["Employees_Left"] /

    jobrole_analysis["Total_Employees"] * 100

)

jobrole_analysis = jobrole_analysis.sort_values(

    by="Attrition_Rate",

    ascending=False

)

print(jobrole_analysis)


# ==========================================
# 9. WORK-LIFE BALANCE VS ATTRITION
# ==========================================

print("\n========== WORK-LIFE BALANCE VS ATTRITION ==========")

worklife_analysis = df.groupby("WorkLifeBalance").agg(

    Total_Employees=("EmployeeNumber", "count"),

    Employees_Left=("Attrition", lambda x: (x == "Yes").sum())

)

worklife_analysis["Attrition_Rate"] = (

    worklife_analysis["Employees_Left"] /

    worklife_analysis["Total_Employees"] * 100

)

print(worklife_analysis)


# ==========================================
# 10. BUSINESS TRAVEL VS ATTRITION
# ==========================================

print("\n========== BUSINESS TRAVEL VS ATTRITION ==========")

travel_analysis = df.groupby("BusinessTravel").agg(

    Total_Employees=("EmployeeNumber", "count"),

    Employees_Left=("Attrition", lambda x: (x == "Yes").sum())

)

travel_analysis["Attrition_Rate"] = (

    travel_analysis["Employees_Left"] /

    travel_analysis["Total_Employees"] * 100

)

travel_analysis = travel_analysis.sort_values(

    by="Attrition_Rate",

    ascending=False

)

print(travel_analysis)


# ==========================================
# 11. WORK EXPERIENCE VS ATTRITION
# ==========================================

print("\n========== WORK EXPERIENCE VS ATTRITION ==========")

experience_analysis = df.groupby("TotalWorkingYears").agg(

    Total_Employees=("EmployeeNumber", "count"),

    Employees_Left=("Attrition", lambda x: (x == "Yes").sum())

)

experience_analysis["Attrition_Rate"] = (

    experience_analysis["Employees_Left"] /

    experience_analysis["Total_Employees"] * 100

)

print(experience_analysis)


# ==========================================
# 12. MARITAL STATUS VS ATTRITION
# ==========================================

print("\n========== MARITAL STATUS VS ATTRITION ==========")

marital_analysis = df.groupby("MaritalStatus").agg(

    Total_Employees=("EmployeeNumber", "count"),

    Employees_Left=("Attrition", lambda x: (x == "Yes").sum())

)

marital_analysis["Attrition_Rate"] = (

    marital_analysis["Employees_Left"] /

    marital_analysis["Total_Employees"] * 100

)

marital_analysis = marital_analysis.sort_values(

    by="Attrition_Rate",

    ascending=False

)

print(marital_analysis)


# ==========================================
# 13. SAVE EDA RESULTS
# ==========================================

OUTPUT_DIR = BASE_DIR / "dataset" / "eda_results"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

department_analysis.to_csv(OUTPUT_DIR / "department_attrition.csv")

age_analysis.to_csv(OUTPUT_DIR / "age_attrition.csv")

overtime_analysis.to_csv(OUTPUT_DIR / "overtime_attrition.csv")

income_analysis.to_csv(OUTPUT_DIR / "income_attrition.csv")

satisfaction_analysis.to_csv(OUTPUT_DIR / "satisfaction_attrition.csv")

jobrole_analysis.to_csv(OUTPUT_DIR / "jobrole_attrition.csv")

worklife_analysis.to_csv(OUTPUT_DIR / "worklife_attrition.csv")

travel_analysis.to_csv(OUTPUT_DIR / "travel_attrition.csv")

experience_analysis.to_csv(OUTPUT_DIR / "experience_attrition.csv")

marital_analysis.to_csv(OUTPUT_DIR / "marital_attrition.csv")

print("\n========== EDA COMPLETED ==========")

print("All analysis results saved successfully!")
