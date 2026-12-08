"""
Corrected risk scoring (Phase 4/6 fix)
- (Model comparison lives in run_corrected_model_comparison.py)
- Scores every employee with OUT-OF-FOLD XGBoost probabilities (5-fold stratified CV, SMOTE inside each
  training fold only), so no employee is scored by a model that saw them during training
- Reports High-Risk only among CURRENTLY ACTIVE employees (Attrition == 'No')
"""
import json
import numpy as np
import pandas as pd
import xgboost as xgb
from imblearn.over_sampling import SMOTE
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (accuracy_score, recall_score, precision_score, roc_auc_score,
                             confusion_matrix, roc_curve)
from sklearn.model_selection import train_test_split, StratifiedKFold

df = pd.read_csv('data/cleaned/hr_features.csv')
y = df['Attrition'].map({'No': 0, 'Yes': 1})
X = pd.get_dummies(df.drop(columns=['Attrition', 'TenureBucket']), drop_first=True).astype(float)
print('COLUMNS', list(df.columns))
print('X shape', X.shape)

# ---------- Part 2: out-of-fold scoring for all 1,470 employees ----------
skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
oof = np.zeros(len(df))
for tr, te in skf.split(X, y):
    Xb2, yb2 = SMOTE(random_state=42).fit_resample(X.iloc[tr], y.iloc[tr])
    m = xgb.XGBClassifier(random_state=42, eval_metric='logloss').fit(Xb2, yb2)
    oof[te] = m.predict_proba(X.iloc[te])[:, 1]
print('OOF AUC (all 1470)', round(roc_auc_score(y, oof), 4))

df['AttritionRiskScore'] = (oof * 100).round(1)
df['RiskTier'] = pd.cut(df['AttritionRiskScore'], [-0.1, 30, 60, 100.1], labels=['Low', 'Medium', 'High'], right=False)
keep = [c for c in ['Department', 'JobRole', 'Attrition', 'OverTime', 'MonthlyIncome', 'YearsAtCompany',
                    'SatisfactionScore', 'StockOptionLevel', 'MaritalStatus', 'AttritionRiskScore', 'RiskTier'] if c in df.columns]
df[keep].to_csv('data/cleaned/hr_risk_scored_corrected.csv', index_label='EmployeeIndex')

act = df[df['Attrition'] == 'No']
print('ACTIVE n', len(act))
print('TIER ALL x ATTRITION'); print(pd.crosstab(df['RiskTier'], df['Attrition']))
print('ACTIVE TIERS', act['RiskTier'].value_counts().to_dict())
hi = act[act['RiskTier'] == 'High']
print('HIGH ACTIVE n', len(hi))
if len(hi):
    print('BY DEPT', hi['Department'].value_counts().to_dict())
    print('BY ROLE', hi['JobRole'].value_counts().head(5).to_dict())
    print('OVERTIME %', round((hi['OverTime'] == 'Yes').mean() * 100, 1), 'company-active', round((act['OverTime'] == 'Yes').mean() * 100, 1))
    print('SATISF', round(hi['SatisfactionScore'].mean(), 2), 'active avg', round(act['SatisfactionScore'].mean(), 2), 'all', round(df['SatisfactionScore'].mean(), 2))
    print('TENURE', round(hi['YearsAtCompany'].mean(), 1), 'active avg', round(act['YearsAtCompany'].mean(), 1), 'all', round(df['YearsAtCompany'].mean(), 1))
    print('ZERO STOCK %', round((hi['StockOptionLevel'] == 0).mean() * 100, 1))
    print('SINGLE %', round((hi['MaritalStatus'] == 'Single').mean() * 100, 1))
    print('AVG INCOME hi', round(hi['MonthlyIncome'].mean(), 1))
print('ACTIVE 30+ (Medium+High) n', int((act['AttritionRiskScore'] >= 30).sum()))
for t in (40, 50, 60):
    print('ACTIVE >=', t, int((act['AttritionRiskScore'] >= t).sum()))
print('LEAVERS flagged High', int(((df['RiskTier'] == 'High') & (df['Attrition'] == 'Yes')).sum()), 'of', int((df['Attrition'] == 'Yes').sum()))
