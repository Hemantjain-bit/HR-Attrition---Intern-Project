"""
predict_new_employees.py
Use this AFTER the project is done, whenever you get a new batch of employee data
(e.g. 200 new employees) and want to know their attrition risk.

Requirements for your new CSV file:
- Same column names as the original dataset (Age, Department, JobRole, MonthlyIncome, etc.)
- Must NOT include an 'Attrition' column (that's what we're predicting — new/current employees
  don't have this answer yet)

Usage:
    python predict_new_employees.py your_new_data.csv
"""

import pandas as pd
import pickle
import sys

def clean_new_data(df):
    """Same cleaning logic as Week 1 — drop non-informative columns."""
    constant_cols = [col for col in df.columns if df[col].nunique() == 1]
    drop_cols = [c for c in (constant_cols + ['EmployeeNumber']) if c in df.columns]
    return df.drop(columns=drop_cols)

def add_features(df):
    """Same feature engineering as Week 3."""
    def tenure_bucket(years):
        if years <= 2: return '0-2 years'
        elif years <= 5: return '3-5 years'
        elif years <= 10: return '6-10 years'
        else: return '10+ years'

    df['TenureBucket'] = df['YearsAtCompany'].apply(tenure_bucket)
    satisfaction_cols = ['JobSatisfaction', 'EnvironmentSatisfaction', 'RelationshipSatisfaction']
    df['SatisfactionScore'] = df[satisfaction_cols].astype(int).mean(axis=1).round(2)
    return df

def score_employees(df, model):
    """Same model-scoring logic as Week 4 / run_pipeline.py."""
    X = df.drop(columns=['TenureBucket'])
    X_encoded = pd.get_dummies(X, drop_first=True)

    model_features = model.get_booster().feature_names
    for col in model_features:
        if col not in X_encoded.columns:
            X_encoded[col] = 0
    X_encoded = X_encoded[model_features]

    risk_proba = model.predict_proba(X_encoded)[:, 1]
    df['AttritionRiskScore'] = (risk_proba * 100).round(1)

    def risk_tier(score):
        if score < 30: return 'Low'
        elif score < 60: return 'Medium'
        else: return 'High'

    df['RiskTier'] = df['AttritionRiskScore'].apply(risk_tier)
    return df

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python predict_new_employees.py your_new_data.csv")
        sys.exit(1)

    input_file = sys.argv[1]

    print(f"Loading new employee data from {input_file}...")
    new_df = pd.read_csv(input_file)
    print(f"  Loaded {new_df.shape[0]} employees")

    print("Cleaning...")
    new_df = clean_new_data(new_df)

    print("Adding features...")
    new_df = add_features(new_df)

    print("Loading trained model...")
    with open('models/xgboost_attrition_model.pkl', 'rb') as f:
        model = pickle.load(f)

    print("Predicting attrition risk...")
    new_df = score_employees(new_df, model)

    output_file = input_file.replace('.csv', '_scored.csv')
    new_df.to_csv(output_file, index=False)

    print(f"\nDone. Results saved to {output_file}")
    print(f"\nRisk tier breakdown:")
    print(new_df['RiskTier'].value_counts())
