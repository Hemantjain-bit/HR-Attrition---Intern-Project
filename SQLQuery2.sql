-- Q1: Overall attrition rate

USE HR_Attrition;
GO
SELECT
    attrition,
    COUNT(*) AS employee_count,
    ROUND(100.00 * COUNT(*) / (SELECT COUNT(*) FROM fact_employee_attrition), 2) AS percentage
FROM fact_employee_attrition
GROUP BY attrition;

 --Q2: Attrition rate by department
SELECT
    d.department_name,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN f.attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
    ROUND(100.0 * SUM(CASE WHEN f.attrition = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS attrition_rate_pct
FROM fact_employee_attrition f
JOIN dim_department d ON f.department_id = d.department_id
GROUP BY d.department_name
ORDER BY attrition_rate_pct DESC;


-- Q3: Attrition rate by job role
SELECT
    r.jobrole_name,
    COUNT(*) AS total_employees,
    ROUND(100.0 * SUM(CASE WHEN f.attrition = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS attrition_rate_pct
FROM fact_employee_attrition f
JOIN dim_jobrole r ON f.jobrole_id = r.jobrole_id
GROUP BY r.jobrole_name
ORDER BY attrition_rate_pct DESC;


-- Q4: Average tenure by job role
SELECT
    r.jobrole_name,
    ROUND(AVG(CAST(f.years_at_company AS FLOAT)), 1) AS avg_years_at_company
FROM fact_employee_attrition f
JOIN dim_jobrole r ON f.jobrole_id = r.jobrole_id
GROUP BY r.jobrole_name
ORDER BY avg_years_at_company DESC;


-- Q5: Attrition rate by overtime status
SELECT
    overtime,
    COUNT(*) AS total_employees,
    ROUND(100.0 * SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS attrition_rate_pct
FROM fact_employee_attrition
GROUP BY overtime;



-- Q6: Average monthly income - stayed vs left
SELECT
    attrition,
    ROUND(AVG(CAST(monthly_income AS FLOAT)), 0) AS avg_monthly_income
FROM fact_employee_attrition
GROUP BY attrition;


-- Q7: Attrition rate by marital status
SELECT
    marital_status,
    COUNT(*) AS total_employees,
    ROUND(100.0 * SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS attrition_rate_pct
FROM fact_employee_attrition
GROUP BY marital_status
ORDER BY attrition_rate_pct DESC;


-- Q8: Employees with low job satisfaction (1 or 2) who left
SELECT
    job_satisfaction,
    COUNT(*) AS employees_left
FROM fact_employee_attrition
WHERE attrition = 'Yes'
GROUP BY job_satisfaction
ORDER BY job_satisfaction;


--- in terms of percentage
SELECT
    job_satisfaction,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
    ROUND(100.0 * SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS attrition_rate_pct
FROM fact_employee_attrition
GROUP BY job_satisfaction
ORDER BY job_satisfaction;


-- Q9: Salary rank within each department (window function)
SELECT TOP 15
    d.department_name,
    f.employee_id,
    f.monthly_income,
    RANK() OVER (PARTITION BY d.department_name ORDER BY f.monthly_income DESC) AS salary_rank_in_dept
FROM fact_employee_attrition f
JOIN dim_department d ON f.department_id = d.department_id
ORDER BY d.department_name, salary_rank_in_dept;


-- Q10: Distance from home - average, stayed vs left
SELECT
    attrition,
    ROUND(AVG(CAST(distance_from_home AS FLOAT)), 1) AS avg_distance_from_home
FROM fact_employee_attrition
GROUP BY attrition;

-- Q11 (Extra/Insight): "Flight risk" - active employees showing warning signs
SELECT
    f.employee_id,
    d.department_name,
    r.jobrole_name,
    f.job_satisfaction,
    f.overtime,
    f.years_at_company
FROM fact_employee_attrition f
JOIN dim_department d ON f.department_id = d.department_id
JOIN dim_jobrole r ON f.jobrole_id = r.jobrole_id
WHERE f.attrition = 'No'
  AND f.job_satisfaction <= 2
  AND f.overtime = 'Yes'
  AND f.years_at_company <= 2
ORDER BY f.job_satisfaction ASC;