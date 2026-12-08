"""Corrected SHAP outputs (Phase 4 fix): same XGBoost / split / SMOTE-on-train-only protocol as
run_corrected_model_comparison.py, features kept as float so SMOTE interpolates correctly."""
import numpy as np, pandas as pd, shap, xgboost as xgb
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from imblearn.over_sampling import SMOTE
from sklearn.model_selection import train_test_split

df = pd.read_csv('data/cleaned/hr_features.csv')
y = df['Attrition'].map({'No': 0, 'Yes': 1})
X = pd.get_dummies(df.drop(columns=['Attrition', 'TenureBucket']), drop_first=True).astype(float)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
Xb, yb = SMOTE(random_state=42).fit_resample(X_train, y_train)
xg = xgb.XGBClassifier(random_state=42, eval_metric='logloss').fit(Xb, yb)

ex = shap.TreeExplainer(xg)
sv = ex.shap_values(X_test)
plt.figure()
shap.summary_plot(sv, X_test, show=False, max_display=10)
plt.savefig('reports/corrected_plots/shap_summary_corrected.png', dpi=150, bbox_inches='tight')
plt.close()

proba = xg.predict_proba(X_test)[:, 1]
cand = np.where(y_test.values == 1)[0]
i = cand[np.argmax(proba[cand])]
expl = shap.Explanation(values=sv[i], base_values=float(np.ravel(ex.expected_value)[0]),
                        data=X_test.iloc[i].values, feature_names=list(X.columns))
plt.figure()
shap.plots.waterfall(expl, max_display=10, show=False)
plt.savefig('reports/corrected_plots/shap_individual_corrected.png', dpi=150, bbox_inches='tight')
plt.close()

row = df.loc[X_test.index[i]]
print('EMP proba', round(float(proba[i]), 3), 'actual', int(y_test.values[i]))
print('EMP', row[['Department', 'JobRole', 'OverTime', 'BusinessTravel', 'MaritalStatus', 'StockOptionLevel',
                  'JobSatisfaction', 'YearsAtCompany', 'MonthlyIncome', 'DistanceFromHome', 'Age']].to_dict())
top = pd.Series(np.abs(sv).mean(0), index=X.columns).sort_values(ascending=False).head(10)
print('MEANSHAP', {k: round(float(v), 3) for k, v in top.items()})
vals = sorted(zip(sv[i], X.columns), key=lambda t: -abs(t[0]))[:6]
print('EMPSHAP', [(c, round(float(v), 2), float(X_test.iloc[i][c])) for v, c in vals])
