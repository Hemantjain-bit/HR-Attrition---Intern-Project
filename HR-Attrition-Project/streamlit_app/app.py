"""
app.py — HR Attrition Analytics Dashboard (Streamlit)
A simple, presentation-ready web app summarizing the full project.
Run with: streamlit run app.py
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import pickle

st.set_page_config(page_title="HR Attrition Analytics", layout="wide")

# ---- Load data ----
@st.cache_data
def load_data():
    return pd.read_csv('hr_powerbi_ready.csv')

@st.cache_resource
def load_model():
    with open('xgboost_attrition_model.pkl', 'rb') as f:
        return pickle.load(f)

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
    "Risk Tier", options=df['RiskTier'].unique(), default=list(df['RiskTier'].unique())
)

filtered_df = df[df['Department'].isin(dept_filter) & df['RiskTier'].isin(risk_filter)]

# ---- KPI Cards ----
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Employees", len(filtered_df))
attrition_rate = (filtered_df['Attrition'] == 'Yes').mean() * 100
col2.metric("Attrition Rate", f"{attrition_rate:.1f}%")
col3.metric("Avg Monthly Income", f"₹{filtered_df['MonthlyIncome'].mean():,.0f}")
high_risk_count = (filtered_df['RiskTier'] == 'High').sum()
col4.metric("High-Risk Employees", high_risk_count)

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
    c1, c2 = st.columns([1, 2])

    with c1:
        risk_counts = filtered_df['RiskTier'].value_counts().reset_index()
        risk_counts.columns = ['RiskTier', 'Count']
        fig3 = px.pie(risk_counts, names='RiskTier', values='Count', title="Risk Tier Distribution",
                      color='RiskTier',
                      color_discrete_map={'Low': 'green', 'Medium': 'orange', 'High': 'red'})
        st.plotly_chart(fig3, use_container_width=True)

    with c2:
        st.markdown("**High-Risk Employees (sorted by risk score)**")
        high_risk_table = filtered_df[filtered_df['RiskTier'] == 'High'][
            ['EmployeeID', 'Department', 'JobRole', 'AttritionRiskScore', 'OverTime', 'YearsAtCompany']
        ].sort_values('AttritionRiskScore', ascending=False)
        st.dataframe(high_risk_table, use_container_width=True, height=300)

with tab4:
    st.subheader("Predict Attrition Risk for a Hypothetical Employee")
    st.caption("A simple live demo using the trained XGBoost model from Week 4")

    c1, c2, c3 = st.columns(3)
    age = c1.slider("Age", 18, 60, 30)
    monthly_income = c2.number_input("Monthly Income", 1000, 20000, 5000)
    years_at_company = c3.slider("Years at Company", 0, 40, 5)

    c4, c5, c6 = c1, c2, c3
    overtime = c4.selectbox("OverTime", ["Yes", "No"])
    job_satisfaction = c5.slider("Job Satisfaction (1-4)", 1, 4, 3)
    distance = c6.slider("Distance From Home", 1, 30, 10)

    if st.button("Predict Risk"):
        # Build a single-row input matching the model's expected features
        sample = df.drop(columns=['Attrition', 'TenureBucket', 'EmployeeID',
                                   'AttritionRiskScore', 'RiskTier']).iloc[[0]].copy()
        sample['Age'] = age
        sample['MonthlyIncome'] = monthly_income
        sample['YearsAtCompany'] = years_at_company
        sample['OverTime'] = overtime
        sample['JobSatisfaction'] = job_satisfaction
        sample['DistanceFromHome'] = distance

        sample_encoded = pd.get_dummies(sample, drop_first=True)
        model_features = model.get_booster().feature_names
        for col in model_features:
            if col not in sample_encoded.columns:
                sample_encoded[col] = 0
        sample_encoded = sample_encoded[model_features]

        risk_score = model.predict_proba(sample_encoded)[0][1] * 100

        if risk_score < 30:
            st.success(f"Predicted Attrition Risk: {risk_score:.1f}% — Low Risk")
        elif risk_score < 60:
            st.warning(f"Predicted Attrition Risk: {risk_score:.1f}% — Medium Risk")
        else:
            st.error(f"Predicted Attrition Risk: {risk_score:.1f}% — High Risk")

st.divider()
st.caption("Built as part of a 7-week HR Analytics project — data cleaning, SQL, statistics, ML, and business recommendations.")
