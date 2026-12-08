"""
app.py - HR Attrition Analytics Dashboard (Streamlit)
A presentation-ready web app summarizing the full project.
Run with: streamlit run app.py

Risk scores in hr_powerbi_ready.csv are OUT-OF-FOLD predictions (each employee is scored by a model
that never saw them) - see prepare_app_data.py. The High-Risk list shows currently active employees only.
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import pickle

st.set_page_config(page_title="HR Attrition Analytics", layout="wide")

DROP_FOR_MODEL = ['Attrition', 'TenureBucket', 'EmployeeID', 'AttritionRiskScore', 'RiskTier']

# ---- Load data ----
@st.cache_data
def load_data():
    return pd.read_csv('hr_powerbi_ready.csv')

@st.cache_resource
def load_model():
    with open('xgboost_attrition_model.pkl', 'rb') as f:
        return pickle.load(f)

@st.cache_data
def training_matrix():
    d = load_data()
    return pd.get_dummies(d.drop(columns=DROP_FOR_MODEL), drop_first=True).astype(float)

df = load_data()
model = load_model()

# ---- Header ----
st.title("HR Attrition Analytics Dashboard")
st.caption("End-to-end project: data cleaning → SQL → statistics → ML prediction → business recommendations")

# ---- Sidebar filters ----
st.sidebar.header("Filters")
dept_filter = st.sidebar.multiselect(
    "Department", options=df['Department'].unique(), default=list(df['Department'].unique())
)
risk_filter = st.sidebar.multiselect(
    "Risk Tier", options=['Low', 'Medium', 'High'], default=['Low', 'Medium', 'High']
)

filtered_df = df[df['Department'].isin(dept_filter) & df['RiskTier'].isin(risk_filter)]
active_df = filtered_df[filtered_df['Attrition'] == 'No']

# ---- KPI Cards ----
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Employees", len(filtered_df))
attrition_rate = (filtered_df['Attrition'] == 'Yes').mean() * 100 if len(filtered_df) else 0
col2.metric("Attrition Rate", f"{attrition_rate:.1f}%")
col3.metric("Avg Monthly Income", f"₹{filtered_df['MonthlyIncome'].mean():,.0f}" if len(filtered_df) else "-")
high_risk_count = (active_df['RiskTier'] == 'High').sum()
col4.metric("High-Risk Employees (Active)", int(high_risk_count))

st.divider()

# ---- Tabs ----
tab1, tab2, tab3, tab4 = st.tabs(["Overview", "Department Drill-Down", "Attrition Risk", "Predict an Employee"])

with tab1:
    st.subheader("Attrition Overview")
    c1, c2 = st.columns(2)

    with c1:
        dept_attrition = filtered_df.groupby('Department')['Attrition'].apply(
            lambda x: (x == 'Yes').mean() * 100
        ).reset_index(name='Attrition Rate %')
        fig1 = px.bar(dept_attrition, x='Department', y='Attrition Rate %',
                      title="Attrition Rate by Department", color='Department')
        st.plotly_chart(fig1, use_container_width=True)

    with c2:
        ot_attrition = filtered_df.groupby('OverTime')['Attrition'].apply(
            lambda x: (x == 'Yes').mean() * 100
        ).reset_index(name='Attrition Rate %')
        fig2 = px.bar(ot_attrition, x='OverTime', y='Attrition Rate %',
                      title="Attrition Rate: OverTime vs No OverTime", color='OverTime')
        st.plotly_chart(fig2, use_container_width=True)

with tab2:
    st.subheader("Department & Job Role Drill-Down")
    role_summary = filtered_df.groupby(['Department', 'JobRole']).agg(
        Total_Employees=('EmployeeID', 'count'),
        Attrition_Rate=('Attrition', lambda x: round((x == 'Yes').mean() * 100, 1)),
        Avg_Monthly_Income=('MonthlyIncome', lambda x: round(x.mean(), 0))
    ).reset_index()
    st.dataframe(role_summary, use_container_width=True)

with tab3:
    st.subheader("Attrition Risk (from the trained ML model)")
    st.caption(
        "Scores are out-of-fold predictions: every employee is scored by a model that never saw them. "
        "Tiers: Low < 30%, Medium 30-60%, High >= 60%. Charts and the table below cover currently active employees only."
    )
    c1, c2 = st.columns([1, 2])

    with c1:
        risk_counts = active_df['RiskTier'].value_counts().reset_index()
        risk_counts.columns = ['RiskTier', 'Count']
        fig3 = px.pie(risk_counts, names='RiskTier', values='Count', title="Risk Tier Distribution (Active Employees)",
                      color='RiskTier',
                      color_discrete_map={'Low': 'green', 'Medium': 'orange', 'High': 'red'})
        st.plotly_chart(fig3, use_container_width=True)

    with c2:
        st.markdown("**High-Risk Active Employees (sorted by risk score)**")
        high_risk_table = active_df[active_df['RiskTier'] == 'High'][
            ['EmployeeID', 'Department', 'JobRole', 'AttritionRiskScore', 'OverTime', 'YearsAtCompany']
        ].sort_values('AttritionRiskScore', ascending=False)
        st.dataframe(high_risk_table, use_container_width=True, height=300)

with tab4:
    st.subheader("Predict Attrition Risk for a Hypothetical Employee")
    st.caption("Live demo using the XGBoost model trained on all 1,470 employees. "
               "Attributes not set below are held at typical (median) values.")

    c1, c2, c3 = st.columns(3)
    age = c1.slider("Age", 18, 60, 30)
    monthly_income = c2.number_input("Monthly Income", 1000, 20000, 5000)
    years_at_company = c3.slider("Years at Company", 0, 40, 5)

    c4, c5, c6 = c1, c2, c3
    overtime = c4.selectbox("OverTime", ["Yes", "No"])
    job_satisfaction = c5.slider("Job Satisfaction (1-4)", 1, 4, 3)
    distance = c6.slider("Distance From Home", 1, 30, 10)

    c7, c8, c9 = c1, c2, c3
    marital = c7.selectbox("Marital Status", ["Single", "Married", "Divorced"], index=1)
    travel = c8.selectbox("Business Travel", ["Non-Travel", "Travel_Rarely", "Travel_Frequently"], index=1)
    stock_level = c9.slider("Stock Option Level (0-3)", 0, 3, 1)

    if st.button("Predict Risk"):
        X_all = training_matrix()
        model_features = model.get_booster().feature_names
        sample = X_all[model_features].median()          # typical employee
        sample['Age'] = age
        sample['MonthlyIncome'] = monthly_income
        sample['YearsAtCompany'] = years_at_company
        sample['JobSatisfaction'] = job_satisfaction
        sample['DistanceFromHome'] = distance
        sample['OverTime_Yes'] = 1.0 if overtime == "Yes" else 0.0
        sample['StockOptionLevel'] = stock_level
        for name, active in [('MaritalStatus_Single', marital == "Single"), ('MaritalStatus_Married', marital == "Married"),
                             ('BusinessTravel_Travel_Frequently', travel == "Travel_Frequently"),
                             ('BusinessTravel_Travel_Rarely', travel == "Travel_Rarely")]:
            if name in sample.index:
                sample[name] = 1.0 if active else 0.0
        # keep tenure fields consistent with the chosen years at company
        for name in ['YearsInCurrentRole', 'YearsWithCurrManager', 'YearsSinceLastPromotion']:
            if name in sample.index:
                sample[name] = min(X_all[name].median(), years_at_company)
        if 'TotalWorkingYears' in sample.index:
            sample['TotalWorkingYears'] = max(X_all['TotalWorkingYears'].median(), years_at_company)
        if 'SatisfactionScore' in sample.index:           # keep the engineered composite consistent
            sample['SatisfactionScore'] = (
                job_satisfaction
                + X_all['EnvironmentSatisfaction'].median()
                + X_all['RelationshipSatisfaction'].median()
            ) / 3

        row = pd.DataFrame([sample[model_features]])
        risk_score = model.predict_proba(row)[0][1] * 100

        if risk_score < 30:
            st.success(f"Predicted Attrition Risk: {risk_score:.1f}% — Low Risk")
        elif risk_score < 60:
            st.warning(f"Predicted Attrition Risk: {risk_score:.1f}% — Medium Risk")
        else:
            st.error(f"Predicted Attrition Risk: {risk_score:.1f}% — High Risk")

st.divider()
st.caption("Built as part of a 7-week HR Analytics project — data cleaning, SQL, statistics, ML, and business recommendations.")
