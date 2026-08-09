# Week 1 Findings Summary — Data Cleaning & EDA

## Dataset Overview
- 1,470 employee records, 35 columns raw → 31 columns after cleaning
- Zero missing values across the entire dataset (verified, not assumed)
- Overall attrition rate: **16.12%** (237 of 1,470 employees left)

## Cleaning Actions Taken
1. Removed 3 zero-variance columns (`EmployeeCount`, `Over18`, `StandardHours`) — verified constant via `.nunique() == 1`
2. Removed `EmployeeNumber` (unique ID, no predictive signal)
3. Re-typed 8 ordinal fields (Education, JobSatisfaction, EnvironmentSatisfaction, JobLevel, WorkLifeBalance, RelationshipSatisfaction, PerformanceRating, JobInvolvement) from raw integers to ordered categories

## Key Data Quality Findings
- **Compensation fields don't reconcile:** DailyRate, HourlyRate, MonthlyRate, and MonthlyIncome show near-zero correlation with each other (all |r| < 0.04) — flagged as likely synthetic rather than real payroll-linked data
- **PerformanceRating has almost no variance:** only values 3 and 4 appear (1,244 vs 226 employees) — no 1s or 2s exist in the data at all, limiting its usefulness as a predictive feature
- **Target class imbalance confirmed:** 83.88% No / 16.12% Yes — must be handled explicitly in Week 3 modeling (SMOTE or class weighting), not ignored

## Early Attrition Signals (from EDA)
| Factor | Finding |
|---|---|
| OverTime | **30.53%** attrition if working overtime vs **10.44%** if not — strongest single driver found |
| Department | Sales (20.63%) and HR (19.05%) attrite more than R&D (13.84%) |
| Job Role | Sales Representative highest at **39.76%** attrition; Research Director lowest at 2.50% |
| Marital Status | Single employees attrite most (25.53%) vs Married (12.48%) and Divorced (10.09%) |
| Income | Employees who left generally have lower median MonthlyIncome |
| Tenure | Employees who left generally have shorter YearsAtCompany |

## One-line Summary for Slide
"In Week 1, a 35-column, 1,470-row HR dataset was profiled, verified for completeness, and cleaned by
removing 4 non-informative columns and correcting ordinal data types. Early EDA already surfaced strong
signals — overtime employees attrite at nearly 3x the rate of non-overtime employees — setting up the
statistical validation done in Weeks 2-3."
