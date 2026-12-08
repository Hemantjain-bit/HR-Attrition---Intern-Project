# Data Dictionary — IBM HR Analytics Employee Attrition Dataset

1,470 rows × 35 columns (raw). 31 columns retained after Week 1 cleaning.

| Column | Type | HR Meaning | Relevance to Attrition |
|---|---|---|---|
| Age | int | Employee age in years | Younger employees historically attrite more |
| Attrition | str | Target variable — did the employee leave? (Yes/No) | This is what we're predicting |
| BusinessTravel | str | Frequency of work travel | Frequent travel can drive burnout |
| DailyRate | int | Daily pay rate | Compensation signal (see Week 1 inconsistency note) |
| Department | str | Sales / R&D / HR | Attrition varies significantly by department |
| DistanceFromHome | int | Commute distance (km/miles) | Long commutes correlate with attrition |
| Education | int (ordinal 1-5) | Education level | 1=Below College ... 5=Doctor |
| EducationField | str | Field of study | Context for role fit |
| EmployeeCount | int | Always 1 | **Removed — zero variance** |
| EmployeeNumber | int | Unique employee ID | **Removed — no analytical signal** |
| EnvironmentSatisfaction | int (ordinal 1-4) | Satisfaction with work environment | Strong attrition driver |
| Gender | str | Male/Female | Demographic context |
| HourlyRate | int | Hourly pay rate | Compensation signal |
| JobInvolvement | int (ordinal 1-4) | Engagement in role | Lower involvement → higher attrition risk |
| JobLevel | int (ordinal 1-5) | Seniority level | Junior levels attrite more |
| JobRole | str | Specific job title | Attrition varies sharply by role (Sales Rep highest) |
| JobSatisfaction | int (ordinal 1-4) | Satisfaction with job | Core attrition driver |
| MaritalStatus | str | Single/Married/Divorced | Single employees attrite more |
| MonthlyIncome | int | Monthly salary | Used in ROI/cost-of-attrition calculation |
| MonthlyRate | int | Separate monthly rate field | **Found inconsistent with other pay fields** |
| NumCompaniesWorked | int | Job-hopping history | Higher = potentially more attrition-prone |
| Over18 | str | Always 'Y' | **Removed — zero variance** |
| OverTime | str | Works overtime? (Yes/No) | **Strongest single attrition driver found (30.5% vs 10.4%)** |
| PercentSalaryHike | int | Last raise percentage | Retention lever |
| PerformanceRating | int (ordinal, only 3-4 present) | Performance score | **Flagged — near-zero variance, limited predictive use** |
| RelationshipSatisfaction | int (ordinal 1-4) | Satisfaction with workplace relationships | Attrition driver |
| StandardHours | int | Always 80 | **Removed — zero variance** |
| StockOptionLevel | int | Equity compensation level | Retention lever |
| TotalWorkingYears | int | Total career length | Tenure-related signal |
| TrainingTimesLastYear | int | Training sessions attended | Engagement signal |
| WorkLifeBalance | int (ordinal 1-4) | Self-reported work-life balance | Attrition driver |
| YearsAtCompany | int | Tenure at current company | Newer employees attrite more |
| YearsInCurrentRole | int | Time in current role | Stagnation signal |
| YearsSinceLastPromotion | int | Time since last promotion | Retention lever |
| YearsWithCurrManager | int | Time with current manager | Manager relationship signal |

## Columns Removed in Week 1 (with proof)
- `EmployeeCount` — constant value `1` for all 1,470 rows
- `Over18` — constant value `'Y'` for all 1,470 rows
- `StandardHours` — constant value `80` for all 1,470 rows
- `EmployeeNumber` — unique ID, no analytical signal

## Data Quality Finding: Compensation Field Inconsistency
`DailyRate`, `HourlyRate`, `MonthlyRate`, and `MonthlyIncome` were cross-correlated and found to have
near-zero correlation with each other (all |r| < 0.04), and implied values (e.g. `MonthlyRate / 30`) do not
match `DailyRate`. This indicates these fields are independently/synthetically generated rather than
derived from a single real payroll system — documented rather than assumed reliable.
