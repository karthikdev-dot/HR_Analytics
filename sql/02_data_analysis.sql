CREATE DATABASE hr_analytics_db;

USE hr_analytics_db;

   SELECT
    Attrition,
    COUNT(*) AS employee_count
FROM hr_analytics
GROUP BY Attrition;


-- Overall Attrition Rate

SELECT
    COUNT(*) AS total_employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS attrition_rate
FROM hr_analytics;


-- 4. DEPARTMENT-WISE ATTRITION

SELECT
    Department,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS attrition_rate
FROM hr_analytics
GROUP BY Department
ORDER BY attrition_rate DESC;


-- 5. AGE-WISE ATTRITION

SELECT
    CASE
        WHEN Age < 25 THEN 'Below 25'
        WHEN Age BETWEEN 25 AND 34 THEN '25-34'
        WHEN Age BETWEEN 35 AND 44 THEN '35-44'
        WHEN Age BETWEEN 45 AND 54 THEN '45-54'
        ELSE '55+'
    END AS age_group,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS attrition_rate
FROM hr_analytics
GROUP BY age_group
ORDER BY MIN(Age);


-- 6. GENDER-WISE ATTRITION

SELECT
    Gender,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS attrition_rate
FROM hr_analytics
GROUP BY Gender;


-- 7. JOB ROLE ANALYSIS

SELECT
    JobRole,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS attrition_rate
FROM hr_analytics
GROUP BY JobRole
ORDER BY attrition_rate DESC;


-- 8. SALARY ANALYSIS

SELECT
    Attrition,
    ROUND(AVG(MonthlyIncome), 2) AS average_monthly_income
FROM hr_analytics
GROUP BY Attrition;


-- Average Salary by Department

SELECT
    Department,
    ROUND(AVG(MonthlyIncome), 2) AS average_salary
FROM hr_analytics
GROUP BY Department
ORDER BY average_salary DESC;


-- 9. OVERTIME ANALYSIS

SELECT
    OverTime,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS attrition_rate
FROM hr_analytics
GROUP BY OverTime;


-- 10. BUSINESS TRAVEL ANALYSIS

SELECT
    BusinessTravel,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS attrition_rate
FROM hr_analytics
GROUP BY BusinessTravel;


-- 11. EXPERIENCE ANALYSIS

SELECT
    Attrition,
    ROUND(AVG(TotalWorkingYears), 2) AS average_working_years,
    ROUND(AVG(YearsAtCompany), 2) AS average_years_at_company
FROM hr_analytics
GROUP BY Attrition;


-- 12. JOB SATISFACTION ANALYSIS

SELECT
    JobSatisfaction,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left
FROM hr_analytics
GROUP BY JobSatisfaction
ORDER BY JobSatisfaction;


-- 13. MARITAL STATUS ANALYSIS

SELECT
    MaritalStatus,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS attrition_rate
FROM hr_analytics
GROUP BY MaritalStatus;


-- 14. EDUCATION FIELD ANALYSIS

SELECT
    EducationField,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left
FROM hr_analytics
GROUP BY EducationField
ORDER BY employees_left DESC;


-- 15. TOP 5 JOB ROLES WITH HIGHEST ATTRITION

SELECT
    JobRole,
    COUNT(*) AS employees_left
FROM hr_analytics
WHERE Attrition = 'Yes'
GROUP BY JobRole
ORDER BY employees_left DESC
LIMIT 5;


-- 16. LOW SATISFACTION EMPLOYEES WHO LEFT

SELECT
    EmployeeNumber,
    Department,
    JobRole,
    JobSatisfaction,
    MonthlyIncome
FROM hr_analytics
WHERE Attrition = 'Yes'
AND JobSatisfaction <= 2;


-- 17. EMPLOYEES WORKING OVERTIME WITH BELOW-AVERAGE SALARY

SELECT
    EmployeeNumber,
    Age,
    Department,
    JobRole,
    MonthlyIncome,
    OverTime
FROM hr_analytics
WHERE OverTime = 'Yes'
AND MonthlyIncome < (
    SELECT AVG(MonthlyIncome)
    FROM hr_analytics
);


-- 18. ATTRITION BY YEARS AT COMPANY

SELECT
    YearsAtCompany,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left
FROM hr_analytics
GROUP BY YearsAtCompany
ORDER BY YearsAtCompany;


-- 19. ATTRITION BY DISTANCE FROM HOME

SELECT
    DistanceFromHome,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left
FROM hr_analytics
GROUP BY DistanceFromHome
ORDER BY DistanceFromHome;


-- 20. FINAL BUSINESS SUMMARY

SELECT
    Department,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
    ROUND(AVG(MonthlyIncome), 2) AS average_salary,
    ROUND(AVG(JobSatisfaction), 2) AS average_job_satisfaction
FROM hr_analytics
GROUP BY Department
ORDER BY employees_left DESC;