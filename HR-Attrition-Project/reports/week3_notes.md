# Week 3 Findings Summary — Statistical Analysis & Feature Engineering

## Purpose
Week 1 spotted patterns from charts alone (e.g. "overtime looks linked to attrition"). Week 3 checks
whether these patterns are statistically real, not just visual coincidence — and prepares the data for
Week 4's modeling.

## Hypothesis Test 1: Chi-Square (Department vs Attrition)
- Chi-square statistic: 10.796
- **P-value: 0.00453** (below 0.05 → statistically significant)
- **Conclusion:** Department is genuinely related to Attrition — not a random pattern.

## Hypothesis Test 2: T-Test (Monthly Income — Stayed vs Left)
- Average income (stayed): ₹6,833
- Average income (left): ₹4,787
- **P-value: <0.00001** (far below 0.05 → highly significant)
- **Conclusion:** The income gap between employees who left and stayed is statistically real.

## Correlation & Multicollinearity (VIF) Check
| Feature | VIF |
|---|---|
| Age | 16.44 (high) |
| TotalWorkingYears | 12.15 (high) |
| MonthlyIncome | 7.20 (moderate) |
| EnvironmentSatisfaction | 5.98 (moderate) |
| JobSatisfaction | 5.93 (moderate) |
| YearsAtCompany | 3.86 (low) |
| DistanceFromHome | 2.20 (low) |

**Finding:** `Age` and `TotalWorkingYears` are highly correlated with each other (makes intuitive sense —
older employees have worked more years overall). No column was dropped, since the Week 4 model
(XGBoost) is tree-based and not sensitive to this the way linear models are — flagged for revisiting only
if Logistic Regression results look unstable.

## Feature Engineering
1. **TenureBucket** — grouped `YearsAtCompany` into 4 readable ranges (0-2, 3-5, 6-10, 10+ years)
2. **SatisfactionScore** — average of JobSatisfaction, EnvironmentSatisfaction, and RelationshipSatisfaction
   - Stayed: 2.76 average
   - Left: 2.51 average
   - Confirms this new composite feature carries real signal

## Class Imbalance Handling (SMOTE)
- Before: 1,233 "No" / 237 "Yes" (83.88% / 16.12%)
- After SMOTE: 1,233 / 1,233 (perfectly balanced)
- Confirms the technique works correctly on this data; will be applied properly during Week 4's
  train/test split (only on training data, to avoid data leakage)

## One-line Summary for Slide
"Week 3 statistically validated Week 1's early signals — a chi-square test confirmed Department genuinely
relates to Attrition (p=0.0045), and a t-test confirmed the income gap between leavers and stayers is real
(p<0.00001). A VIF check flagged Age and TotalWorkingYears as correlated but didn't require dropping
either, since Week 4's model handles this well. Two new features were engineered, and SMOTE was confirmed
ready to balance the 84%/16% class split for modeling."
