# Streamlit App — Bonus Interactive Dashboard

A simple, presentation-ready web app summarizing the full project. This is a **bonus addition**, not a
replacement for the Power BI dashboard (Week 5), which remains the main deliverable expected for this
project.

## What it shows
- **Overview tab:** KPI cards + attrition by department and overtime status
- **Department Drill-Down tab:** table of attrition rate and income by department/role
- **Attrition Risk tab:** risk tier breakdown (pie chart) + the actual High-Risk employee list from the
  Week 4 model
- **Predict an Employee tab:** a live demo — enter some values, get a real prediction from the trained
  model

## How to run
```bash
cd streamlit_app
pip install streamlit plotly pandas xgboost
streamlit run app.py
```
It will open in your browser automatically at `http://localhost:8501`.

## Known limitation (be aware of this before demoing live)
The "Predict an Employee" tab only lets you adjust 6 fields (Age, Income, Years at Company, OverTime,
Job Satisfaction, Distance From Home) — every other field is copied from one real employee in the
dataset and held fixed. This keeps the demo simple, but means unusual combinations of inputs can
occasionally produce results that don't match simple intuition, since the other 25+ hidden fields
aren't adjusted to match. For a live demo, stick to realistic, moderate input values and it will behave
sensibly — treat this tab as an illustrative demo of the model working, not a fully validated
what-if tool for every possible input combination.

## Files
- `app.py` — the Streamlit app
- `hr_powerbi_ready.csv` — local copy of the final dataset (same file used by Power BI)
- `xgboost_attrition_model.pkl` — local copy of the trained model
