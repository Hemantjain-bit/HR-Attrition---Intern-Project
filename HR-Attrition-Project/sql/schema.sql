-- schema.sql
-- Star schema for HR Attrition Analytics
-- One fact table (employee-level attrition data) + 3 simple dimension tables

CREATE TABLE dim_department (
    department_id INTEGER PRIMARY KEY,
    department_name TEXT
);

CREATE TABLE dim_jobrole (
    jobrole_id INTEGER PRIMARY KEY,
    jobrole_name TEXT
);

CREATE TABLE dim_education (
    education_id INTEGER PRIMARY KEY,
    education_level TEXT
);

CREATE TABLE fact_employee_attrition (
    employee_id INTEGER PRIMARY KEY AUTOINCREMENT,
    department_id INTEGER,
    jobrole_id INTEGER,
    education_id INTEGER,
    age INTEGER,
    attrition TEXT,
    monthly_income INTEGER,
    overtime TEXT,
    years_at_company INTEGER,
    job_satisfaction INTEGER,
    environment_satisfaction INTEGER,
    distance_from_home INTEGER,
    marital_status TEXT,
    FOREIGN KEY (department_id) REFERENCES dim_department(department_id),
    FOREIGN KEY (jobrole_id) REFERENCES dim_jobrole(jobrole_id),
    FOREIGN KEY (education_id) REFERENCES dim_education(education_id)
);
