# HR Attrition Analytics — End-to-End Project

A complete HR analytics pipeline: data cleaning → SQL modeling → statistical validation → machine
learning prediction → Power BI dashboard → business recommendations, built on the IBM HR Analytics
Employee Attrition dataset (1,470 employees, 35 columns).

## Problem
Employee attrition costs money — recruiting, onboarding, and lost productivity. This project identifies
*why* employees leave, *predicts* which currently active employees are at risk, and *quantifies* what
retention efforts are actually worth in rupees.

## Data
IBM HR Analytics Employee Attrition & Performance dataset (Kaggle). 1,470 employees, 35 original columns
covering demographics, compensation, satisfaction, and tenure.

## Approach
| Week | What was done |
|---|---|
| 1 | Cleaned and profiled the dataset; verified data quality issues (compensation field inconsistencies, zero-variance columns); ran initial EDA |
| 2 | Designed a star-schema database in Microsoft SQL Server (fact + 3 dimension tables); wrote 11 business queries including a window-function salary ranking and a "flight risk" query |
| 3 | Statistically validated Week 1's findings (chi-square, t-test); checked multicollinearity (VIF); engineered 2 new features; confirmed SMOTE for class imbalance |
| 4 | Trained and honestly compared Logistic Regression vs XGBoost; added SHAP explainability |
| 5 | Built a Power BI dashboard with department drill-downs, risk-tier views, and retention ROI cards |
| 6 | Translated model output into a business case: cost of attrition, ROI scenarios, 6 concrete recommendations |
| 7 | Automated the full pipeline into one script; final documentation and cleanup |

## Key Results
- **16.12% attrition rate** (237 of 1,470 employees)
- **Strongest driver found:** OverTime — 30.53% attrition vs 10.44% for non-overtime employees
- **211 currently active employees flagged High-Risk** by the trained model (95% concentrated in
  Research & Development and Sales)
- **Estimated annual cost of attrition: ₹2.04–2.72 crore** (1.5x-2x salary replacement multiplier)
- Even a 10% reduction in High-Risk attrition saves an estimated **₹17.9 lakh/year**

## Business Impact
See `reports/business_recommendations.md` for the full write-up: 6 concrete, data-grounded
recommendations (overtime policy review, targeted stock options, department-prioritized retention effort,
and more).

## Project Structure
```
HR-Attrition-Project/
  data/
    raw/                          → original dataset
    cleaned/                      → cleaned, feature-engineered, and Power BI-ready datasets
  notebooks/
    01_data_cleaning_eda.ipynb              → Week 1
    02_statistical_analysis_feature_engineering.ipynb  → Week 3
    03_predictive_modeling.ipynb            → Week 4
  sql/                            → SQL Server star schema, business queries (Week 2)
                                     (schema_and_load_sqlserver.sql = schema + data load, business_queries_sqlserver.sql = 11 business queries)
                                     (schema.sql, load_to_sql.py, hr_attrition.db = earlier SQLite version, kept for reference)
  models/                         → trained XGBoost model (Week 4)
  powerbi/                        → DAX/build guide + .pbix dashboard (Week 5)
  streamlit_app/                  → interactive web app (Week 7 bonus)
  reports/                        → data dictionary, weekly findings, business recommendations
  run_pipeline.py                 → runs the full pipeline end-to-end (Week 7)
```

## How to Run
```bash
pip install pandas numpy scikit-learn xgboost shap imbalanced-learn matplotlib seaborn streamlit plotly

# Run the full pipeline (cleaning -> features -> model scoring -> export)
python run_pipeline.py

# Or explore individual notebooks
jupyter notebook notebooks/

# Run the interactive dashboard
streamlit run streamlit_app/app.py
```

## Tools Used
Python (pandas, scikit-learn, XGBoost, SHAP), Microsoft SQL Server (SSMS), Power BI, Streamlit.

## Status
Weeks 1-4, 6, and 7 are fully built and executed with real, verified results. Week 5 (Power BI dashboard)
has the dataset, DAX measures, and full build guide ready — the `.pbix` file itself is built manually in
Power BI Desktop following `powerbi/dashboard_build_guide.md`.
