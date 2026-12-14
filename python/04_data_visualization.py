
# ==========================================
# HR ANALYTICS - DATA VISUALIZATION
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from pathlib import Path

# ==========================================
# 1. LOAD DATASET
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "dataset" / "HR_Analytics_Cleaned.csv"

OUTPUT_DIR = BASE_DIR / "visualizations"

OUTPUT_DIR.mkdir(exist_ok=True)

df = pd.read_csv(INPUT_FILE)

print("Dataset Loaded Successfully!")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])


# ==========================================
# 2. SET VISUALIZATION STYLE
# ==========================================

sns.set_theme(style="whitegrid")

plt.rcParams["figure.figsize"] = (10, 6)


# ==========================================
# 3. OVERALL ATTRITION
# ==========================================

plt.figure()

sns.countplot(data=df, x="Attrition")

plt.title("Overall Employee Attrition")
plt.xlabel("Attrition")
plt.ylabel("Number of Employees")

plt.tight_layout()

plt.savefig(OUTPUT_DIR / "01_overall_attrition.png")
plt.show()


# ==========================================
# 4. DEPARTMENT-WISE ATTRITION
# ==========================================

department_attrition = (
    df.groupby("Department")["Attrition"]
    .apply(lambda x: (x == "Yes").mean() * 100)
    .reset_index(name="Attrition Rate")
)

plt.figure()

sns.barplot(
    data=department_attrition,
    x="Department",
    y="Attrition Rate"
)

plt.title("Department-Wise Attrition Rate")
plt.xlabel("Department")
plt.ylabel("Attrition Rate (%)")

plt.tight_layout()

plt.savefig(OUTPUT_DIR / "02_department_attrition.png")
plt.show()


# ==========================================
# 5. AGE GROUP-WISE ATTRITION
# ==========================================

df["AgeGroup"] = pd.cut(
    df["Age"],
    bins=[17, 25, 35, 45, 55, 60],
    labels=["18-25", "26-35", "36-45", "46-55", "56-60"]
)

age_attrition = (
    df.groupby("AgeGroup", observed=False)["Attrition"]
    .apply(lambda x: (x == "Yes").mean() * 100)
    .reset_index(name="Attrition Rate")
)

plt.figure()

sns.barplot(
    data=age_attrition,
    x="AgeGroup",
    y="Attrition Rate"
)

plt.title("Age Group-Wise Attrition Rate")
plt.xlabel("Age Group")
plt.ylabel("Attrition Rate (%)")

plt.tight_layout()

plt.savefig(OUTPUT_DIR / "03_age_attrition.png")
plt.show()


# ==========================================
# 6. OVERTIME IMPACT
# ==========================================

overtime_attrition = (
    df.groupby("OverTime")["Attrition"]
    .apply(lambda x: (x == "Yes").mean() * 100)
    .reset_index(name="Attrition Rate")
)

plt.figure()

sns.barplot(
    data=overtime_attrition,
    x="OverTime",
    y="Attrition Rate"
)

plt.title("Overtime vs Employee Attrition")
plt.xlabel("Overtime")
plt.ylabel("Attrition Rate (%)")

plt.tight_layout()

plt.savefig(OUTPUT_DIR / "04_overtime_attrition.png")
plt.show()


# ==========================================
# 7. JOB ROLE-WISE ATTRITION
# ==========================================

jobrole_attrition = (
    df.groupby("JobRole")["Attrition"]
    .apply(lambda x: (x == "Yes").mean() * 100)
    .reset_index(name="Attrition Rate")
    .sort_values("Attrition Rate", ascending=False)
)

plt.figure(figsize=(12, 6))

sns.barplot(
    data=jobrole_attrition,
    x="Attrition Rate",
    y="JobRole"
)

plt.title("Job Role-Wise Attrition Rate")
plt.xlabel("Attrition Rate (%)")
plt.ylabel("Job Role")

plt.tight_layout()

plt.savefig(OUTPUT_DIR / "05_jobrole_attrition.png")
plt.show()


# ==========================================
# 8. MONTHLY INCOME COMPARISON
# ==========================================

plt.figure()

sns.boxplot(
    data=df,
    x="Attrition",
    y="MonthlyIncome"
)

plt.title("Monthly Income vs Employee Attrition")
plt.xlabel("Attrition")
plt.ylabel("Monthly Income")

plt.tight_layout()

plt.savefig(OUTPUT_DIR / "06_monthly_income.png")
plt.show()


# ==========================================
# 9. JOB SATISFACTION ANALYSIS
# ==========================================

satisfaction_attrition = (
    df.groupby("JobSatisfaction")["Attrition"]
    .apply(lambda x: (x == "Yes").mean() * 100)
    .reset_index(name="Attrition Rate")
)

plt.figure()

sns.barplot(
    data=satisfaction_attrition,
    x="JobSatisfaction",
    y="Attrition Rate"
)

plt.title("Job Satisfaction vs Attrition")
plt.xlabel("Job Satisfaction Level")
plt.ylabel("Attrition Rate (%)")

plt.tight_layout()

plt.savefig(OUTPUT_DIR / "07_job_satisfaction.png")
plt.show()


# ==========================================
# 10. WORK-LIFE BALANCE ANALYSIS
# ==========================================

worklife_attrition = (
    df.groupby("WorkLifeBalance")["Attrition"]
    .apply(lambda x: (x == "Yes").mean() * 100)
    .reset_index(name="Attrition Rate")
)

plt.figure()

sns.barplot(
    data=worklife_attrition,
    x="WorkLifeBalance",
    y="Attrition Rate"
)

plt.title("Work-Life Balance vs Attrition")
plt.xlabel("Work-Life Balance Level")
plt.ylabel("Attrition Rate (%)")

plt.tight_layout()

plt.savefig(OUTPUT_DIR / "08_worklife_balance.png")
plt.show()


# ==========================================
# 11. BUSINESS TRAVEL ANALYSIS
# ==========================================

travel_attrition = (
    df.groupby("BusinessTravel")["Attrition"]
    .apply(lambda x: (x == "Yes").mean() * 100)
    .reset_index(name="Attrition Rate")
)

plt.figure()

sns.barplot(
    data=travel_attrition,
    x="BusinessTravel",
    y="Attrition Rate"
)

plt.title("Business Travel vs Attrition")
plt.xlabel("Business Travel")
plt.ylabel("Attrition Rate (%)")

plt.tight_layout()

plt.savefig(OUTPUT_DIR / "09_business_travel.png")
plt.show()


# ==========================================
# 12. MARITAL STATUS ANALYSIS
# ==========================================

marital_attrition = (
    df.groupby("MaritalStatus")["Attrition"]
    .apply(lambda x: (x == "Yes").mean() * 100)
    .reset_index(name="Attrition Rate")
)

plt.figure()

sns.barplot(
    data=marital_attrition,
    x="MaritalStatus",
    y="Attrition Rate"
)

plt.title("Marital Status vs Attrition")
plt.xlabel("Marital Status")
plt.ylabel("Attrition Rate (%)")

plt.tight_layout()

plt.savefig(OUTPUT_DIR / "10_marital_status.png")
plt.show()


# ==========================================
# 13. FINAL MESSAGE
# ==========================================

print("\n===================================")
print("ALL VISUALIZATIONS CREATED!")
print("===================================")

print("Saved Location:", OUTPUT_DIR)