CREATE DATABASE HR_Attrition;
GO
USE HR_Attrition;
GO

select * from [dbo].[hr_cleaned]


CREATE TABLE dim_department (
    department_id INT IDENTITY(1,1) PRIMARY KEY,
    department_name NVARCHAR(50)
);

CREATE TABLE dim_jobrole (
    jobrole_id INT IDENTITY(1,1) PRIMARY KEY,
    jobrole_name NVARCHAR(50)
);

CREATE TABLE dim_education (
    education_id INT IDENTITY(1,1) PRIMARY KEY,
    education_level INT
);

CREATE TABLE fact_employee_attrition (
    employee_id INT IDENTITY(1,1) PRIMARY KEY,
    department_id INT,
    jobrole_id INT,
    education_id INT,
    age INT,
    attrition NVARCHAR(5),
    monthly_income INT,
    overtime NVARCHAR(5),
    years_at_company INT,
    job_satisfaction INT,
    environment_satisfaction INT,
    distance_from_home INT,
    marital_status NVARCHAR(20),
    FOREIGN KEY (department_id) REFERENCES dim_department(department_id),
    FOREIGN KEY (jobrole_id) REFERENCES dim_jobrole(jobrole_id),
    FOREIGN KEY (education_id) REFERENCES dim_education(education_id)
);


EXEC sp_rename 'dbo.hr_cleaned', 'staging_hr_data';

INSERT INTO dim_department (department_name)
SELECT DISTINCT Department FROM staging_hr_data;

INSERT INTO dim_jobrole (jobrole_name)
SELECT DISTINCT JobRole FROM staging_hr_data;

INSERT INTO dim_education (education_level)
SELECT DISTINCT Education FROM staging_hr_data;


-----

INSERT INTO fact_employee_attrition
    (department_id, jobrole_id, education_id, age, attrition, monthly_income,
     overtime, years_at_company, job_satisfaction, environment_satisfaction,
     distance_from_home, marital_status)
SELECT
    d.department_id,
    r.jobrole_id,
    e.education_id,
    s.Age,
    s.Attrition,
    s.MonthlyIncome,
    s.OverTime,
    s.YearsAtCompany,
    s.JobSatisfaction,
    s.EnvironmentSatisfaction,
    s.DistanceFromHome,
    s.MaritalStatus
FROM staging_hr_data s
JOIN dim_department d ON s.Department = d.department_name
JOIN dim_jobrole r ON s.JobRole = r.jobrole_name
JOIN dim_education e ON s.Education = e.education_level;

--------------

SELECT COUNT(*) AS total_employees FROM fact_employee_attrition;
-- Should return 1470

