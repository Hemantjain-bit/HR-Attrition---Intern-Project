"""
Corrected model comparison (Phase 4 fix)
Logistic Regression on unscaled features does not fully converge (lbfgs), so its test metrics change from
run to run / library version to library version. Fix: standardise features inside a pipeline so LR converges
and results are reproducible. Same split, same SMOTE-on-training-only, same XGBoost as notebook 03.
Also adds 5-fold stratified cross-validation, because the test set has only 47 leavers.
"""
import json
import numpy as np
import pandas as pd
import xgboost as xgb
from imblearn.over_sampling import SMOTE
from imblearn.pipeline import Pipeline as ImbPipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (accuracy_score, recall_score, precision_score, roc_auc_score,
                             confusion_matrix, roc_curve)
from sklearn.model_selection import train_test_split, StratifiedKFold, cross_validate
from sklearn.preprocessing import StandardScaler

df = pd.read_csv('data/cleaned/hr_features.csv')
y = df['Attrition'].map({'No': 0, 'Yes': 1})
X = pd.get_dummies(df.drop(columns=['Attrition', 'TenureBucket']), drop_first=True).astype(float)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
Xb, yb = SMOTE(random_state=42).fit_resample(X_train, y_train)

sc = StandardScaler().fit(Xb)
lr = LogisticRegression(max_iter=1000, random_state=42).fit(sc.transform(Xb), yb)
xg = xgb.XGBClassifier(random_state=42, eval_metric='logloss').fit(Xb, yb)

out = {}
for name, pred, proba in [('LR', lr.predict(sc.transform(X_test)), lr.predict_proba(sc.transform(X_test))[:, 1]),
                          ('XGB', xg.predict(X_test), xg.predict_proba(X_test)[:, 1])]:
    cm = confusion_matrix(y_test, pred)
    fpr, tpr, _ = roc_curve(y_test, proba)
    idx = np.linspace(0, len(fpr) - 1, 50).astype(int)
    out[name] = dict(acc=round(accuracy_score(y_test, pred), 4), rec=round(recall_score(y_test, pred), 4),
                     prec=round(precision_score(y_test, pred), 4), auc=round(roc_auc_score(y_test, proba), 4),
                     cm=cm.tolist(), fpr=[round(float(v), 4) for v in fpr[idx]], tpr=[round(float(v), 4) for v in tpr[idx]])
print('TEST', json.dumps(out))

skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
scoring = ['accuracy', 'recall', 'precision', 'roc_auc']
pipes = {'LR': ImbPipeline([('smote', SMOTE(random_state=42)), ('sc', StandardScaler()),
                            ('m', LogisticRegression(max_iter=1000, random_state=42))]),
         'XGB': ImbPipeline([('smote', SMOTE(random_state=42)),
                             ('m', xgb.XGBClassifier(random_state=42, eval_metric='logloss'))])}
cv = {}
for k, p in pipes.items():
    r = cross_validate(p, X, y, cv=skf, scoring=scoring)
    cv[k] = {s: [round(float(r['test_' + s].mean()), 4), round(float(r['test_' + s].std()), 4)] for s in scoring}
print('CV', json.dumps(cv))

# top XGB feature importances (gain-based, from the notebook's XGBoost model)
imp = pd.Series(xg.feature_importances_, index=X.columns).sort_values(ascending=False).head(10)
print('IMP', json.dumps({k: round(float(v), 4) for k, v in imp.items()}))
