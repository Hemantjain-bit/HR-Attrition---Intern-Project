"""
prepare_app_data.py - refresh the Streamlit app's data and model with the corrected evaluation.
- Replaces AttritionRiskScore / RiskTier in hr_powerbi_ready.csv with OUT-OF-FOLD scores
  (each employee scored by a model that never saw them) from run_corrected_scoring.py
- Trains the final XGBoost model on all 1,470 employees (SMOTE on float features) for the live-prediction tab
Run from the streamlit_app folder:  python prepare_app_data.py
"""
import pickle
import numpy as np
import pandas as pd
import xgboost as xgb
from imblearn.over_sampling import SMOTE

app = pd.read_csv('hr_powerbi_ready.csv')
feat = pd.read_csv('../data/cleaned/hr_features.csv')
sc = pd.read_csv('../data/cleaned/hr_risk_scored_corrected.csv')
assert len(app) == len(feat) == len(sc) == 1470
for col in ['Attrition', 'MonthlyIncome', 'Age']:
    assert (app[col].values == feat[col].values).all(), col
assert (sc['Attrition'].values == app['Attrition'].values).all()

app['AttritionRiskScore'] = sc['AttritionRiskScore'].values
app['RiskTier'] = sc['RiskTier'].astype(str).values
app.to_csv('hr_powerbi_ready.csv', index=False)
act = app[app['Attrition'] == 'No']
print('Active tiers:', act['RiskTier'].value_counts().to_dict())

y = feat['Attrition'].map({'No': 0, 'Yes': 1})
X = pd.get_dummies(feat.drop(columns=['Attrition', 'TenureBucket']), drop_first=True).astype(float)
Xb, yb = SMOTE(random_state=42).fit_resample(X, y)
model = xgb.XGBClassifier(random_state=42, eval_metric='logloss').fit(Xb, yb)
with open('xgboost_attrition_model.pkl', 'wb') as f:
    pickle.dump(model, f)
print('Model saved; n features =', len(X.columns))

# consistency check: app dataframe encodes to the same feature matrix as training
Xa = pd.get_dummies(app.drop(columns=['Attrition', 'TenureBucket', 'EmployeeID', 'AttritionRiskScore', 'RiskTier']), drop_first=True).astype(float)
print('Missing vs model:', sorted(set(X.columns) - set(Xa.columns)), '| Extra:', sorted(set(Xa.columns) - set(X.columns)))
print('Encoded matrices equal:', bool(np.allclose(Xa[X.columns].values, X.values)))
