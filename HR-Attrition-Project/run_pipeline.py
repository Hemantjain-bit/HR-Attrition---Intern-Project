"""
run_pipeline.py
Runs the full HR Attrition Analytics pipeline end-to-end, in order:
raw data -> cleaning -> feature engineering -> model scoring -> Power BI-ready export.

This exists to prove the project is a connected system, not disconnected notebooks.
Run from the project root: python run_pipeline.py
"""

import pandas as pd
import pickle
import os

print("=" * 60)
print("HR ATTRITION ANALYTICS — FULL PIPELINE RUN")
print("=" * 60)

# ---- Step 1: Load raw data ----
print("\n[1/5] Loading raw dataset...")
df = pd.read_csv('data/raw/HR-Employee-Attrition.csv')
print(f"      Loaded {df.shape[0]} rows, {df.shape[1]} columns")

# ---- Step 2: Clean (Week 1 logic) ----
print("\n[2/5] Cleaning data...")
constant_cols = [col for col in df.columns if df[col].nunique() == 1]
drop_cols = constant_cols + ['EmployeeNumber']
df_clean = df.drop(columns=drop_cols)

ordinal_cols = ['Education', 'JobSatisfaction', 'EnvironmentSatisfaction', 'JobLevel',
                'WorkLifeBalance', 'RelationshipSatisfaction', 'PerformanceRating', 'JobInvolvement']
for col in ordinal_cols:
    df_clean[col] = df_clean[col].astype('category')

os.makedirs('data/cleaned', exist_ok=True)
df_clean.to_csv('data/cleaned/hr_cleaned.csv', index=False)
print(f"      Dropped {len(drop_cols)} non-informative columns -> {df_clean.shape[1]} columns remain")

# ---- Step 3: Feature engineering (Week 3 logic) ----
print("\n[3/5] Engineering features...")

def tenure_bucket(years):
    if years <= 2:
        return '0-2 years'
    elif years <= 5:
        return '3-5 years'
    elif years <= 10:
        return '6-10 years'
    else:
        return '10+ years'

df_clean['TenureBucket'] = df_clean['YearsAtCompany'].apply(tenure_bucket)

# Cast these back to int just for the mean calculation (they were set to 'category' dtype above,
# which pandas can't average directly)
satisfaction_cols = ['JobSatisfaction', 'EnvironmentSatisfaction', 'RelationshipSatisfaction']
df_clean['SatisfactionScore'] = df_clean[satisfaction_cols].astype(int).mean(axis=1).round(2)

df_clean.to_csv('data/cleaned/hr_features.csv', index=False)
print(f"      Added TenureBucket and SatisfactionScore -> {df_clean.shape[1]} columns")

# ---- Step 4: Score with the trained model (Week 4 logic) ----
print("\n[4/5] Scoring employees with trained model...")
with open('models/xgboost_attrition_model.pkl', 'rb') as f:
    model = pickle.load(f)

X = df_clean.drop(columns=['Attrition', 'TenureBucket'])

# IMPORTANT: the ordinal columns were set to 'category' dtype in Step 2 for cleanliness/documentation
# purposes. But pd.get_dummies() one-hot-encodes ANY category-dtype column, not just true text columns —
# so left as-is, this would incorrectly explode JobSatisfaction/Education/etc into dummy columns instead
# of keeping them as single numeric columns, which is NOT how the model was trained in Week 4.
# Cast them back to plain integers here, right before encoding, to match the model's expected input.
ordinal_cols = ['Education', 'JobSatisfaction', 'EnvironmentSatisfaction', 'JobLevel',
                'WorkLifeBalance', 'RelationshipSatisfaction', 'PerformanceRating', 'JobInvolvement']
for col in ordinal_cols:
    X[col] = X[col].astype(int)

X_encoded = pd.get_dummies(X, drop_first=True)

# Align columns with what the model was trained on (handles any mismatch safely)
model_features = model.get_booster().feature_names
for col in model_features:
    if col not in X_encoded.columns:
        X_encoded[col] = 0
X_encoded = X_encoded[model_features]

risk_proba = model.predict_proba(X_encoded)[:, 1]
df_clean['AttritionRiskScore'] = (risk_proba * 100).round(1)

def risk_tier(score):
    if score < 30:
        return 'Low'
    elif score < 60:
        return 'Medium'
    else:
        return 'High'

df_clean['RiskTier'] = df_clean['AttritionRiskScore'].apply(risk_tier)
print(f"      Risk tiers: {dict(df_clean['RiskTier'].value_counts())}")

# ---- Step 5: Export Power BI / Streamlit-ready file ----
print("\n[5/5] Exporting final dataset...")
df_clean.insert(0, 'EmployeeID', range(1, len(df_clean) + 1))
df_clean.to_csv('data/cleaned/hr_powerbi_ready.csv', index=False)
print(f"      Saved data/cleaned/hr_powerbi_ready.csv ({df_clean.shape[0]} rows, {df_clean.shape[1]} columns)")

print("\n" + "=" * 60)
print("PIPELINE COMPLETE")
print("=" * 60)
