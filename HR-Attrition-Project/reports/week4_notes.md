# Week 4 Findings Summary — Predictive Modeling

## Setup
- Train/test split: 1,176 train / 294 test (80/20, stratified)
- SMOTE applied correctly — only on the training set (986 → 986/986 balanced), never on test data
- 45 features after one-hot encoding categorical columns

## Model Results (Real, on Test Set)

| Metric | Logistic Regression | XGBoost |
|---|---|---|
| Accuracy | 84.4% | **87.4%** |
| Recall | **48.9%** | 38.3% |
| Precision | 51.1% | **69.2%** |
| ROC-AUC | 79.0% | 79.5% |

## Confusion Matrices
**Logistic Regression:** Correctly caught 23 of 47 actual leavers in the test set (recall 48.9%)
**XGBoost:** Correctly caught 18 of 47 actual leavers in the test set (recall 38.3%)

## The Honest Trade-Off (important talking point)
XGBoost wins on accuracy, precision, and ROC-AUC — the "headline" metrics. But **Logistic Regression
actually catches more real at-risk employees** (higher recall). Since Week 4's own framing established
that recall matters more than accuracy for HR (missing an at-risk employee costs more than a false
alarm), this is a genuine trade-off worth presenting honestly rather than automatically picking the
"more advanced" model.

**Decision:** XGBoost was used for the SHAP explainability analysis (pairs naturally with SHAP's
TreeExplainer), while explicitly noting Logistic Regression's recall advantage as a real, defensible
finding — this shows critical evaluation rather than blind model selection.

## SHAP Explainability
- Summary plot generated showing which features push predictions toward "will leave" across the whole
  test set (top drivers visualized)
- One individual employee's prediction explained in detail — a concrete example of translating a model
  output into a specific, explainable reason

## One-line Summary for Slide
"Two models were compared honestly: XGBoost scored higher on accuracy (87.4%) and ROC-AUC, but Logistic
Regression caught more actual at-risk employees (48.9% recall vs 38.3%) — a genuine trade-off, since
recall matters more for HR than raw accuracy. XGBoost was carried forward for SHAP explainability, which
traces every prediction back to specific, understandable factors."
