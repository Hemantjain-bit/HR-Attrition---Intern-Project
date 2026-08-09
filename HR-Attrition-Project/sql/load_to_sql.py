"""
load_to_sql.py
Loads the Week 1 cleaned CSV into a SQLite database using the star schema
defined in schema.sql. Kept simple and readable — basic pandas + sqlite3, no
advanced ORM or ETL tooling, since this is an intern-level project.
"""

import sqlite3
import pandas as pd

# Load cleaned data from Week 1
df = pd.read_csv('../data/cleaned/hr_cleaned.csv')

# Connect to (create) the SQLite database
conn = sqlite3.connect('hr_attrition.db')
cursor = conn.cursor()

# Run the schema file to create empty tables
with open('schema.sql', 'r') as f:
    cursor.executescript(f.read())

# ---- Build dimension tables (simple lookup of unique values) ----
departments = df['Department'].unique()
jobroles = df['JobRole'].unique()
educations = df['Education'].unique()

for i, dept in enumerate(departments, start=1):
    cursor.execute("INSERT INTO dim_department (department_id, department_name) VALUES (?, ?)", (i, dept))

for i, role in enumerate(jobroles, start=1):
    cursor.execute("INSERT INTO dim_jobrole (jobrole_id, jobrole_name) VALUES (?, ?)", (i, role))

for i, edu in enumerate(sorted(educations), start=1):
    cursor.execute("INSERT INTO dim_education (education_id, education_level) VALUES (?, ?)", (i, int(edu)))

conn.commit()

# Build simple lookup dictionaries to map names -> ids
dept_map = {name: i for i, name in enumerate(departments, start=1)}
role_map = {name: i for i, name in enumerate(jobroles, start=1)}
edu_map = {edu: i for i, edu in enumerate(sorted(educations), start=1)}

# ---- Build fact table ----
for _, row in df.iterrows():
    cursor.execute("""
        INSERT INTO fact_employee_attrition (
            department_id, jobrole_id, education_id, age, attrition,
            monthly_income, overtime, years_at_company, job_satisfaction,
            environment_satisfaction, distance_from_home, marital_status
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        dept_map[row['Department']],
        role_map[row['JobRole']],
        edu_map[row['Education']],
        int(row['Age']),
        row['Attrition'],
        int(row['MonthlyIncome']),
        row['OverTime'],
        int(row['YearsAtCompany']),
        int(row['JobSatisfaction']),
        int(row['EnvironmentSatisfaction']),
        int(row['DistanceFromHome']),
        row['MaritalStatus']
    ))

conn.commit()

# Quick check
count = cursor.execute("SELECT COUNT(*) FROM fact_employee_attrition").fetchone()[0]
print(f"Loaded {count} rows into fact_employee_attrition")
print(f"Departments: {len(departments)}, Job Roles: {len(jobroles)}, Education levels: {len(educations)}")

conn.close()
