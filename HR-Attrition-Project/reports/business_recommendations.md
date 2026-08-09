# Business Recommendations — Retention Strategy

Based on the full analysis across Weeks 1-5: data cleaning, SQL analysis, statistical validation, the
predictive model, and the risk scoring it produced.

---

## 1. The Cost of Attrition (Real Numbers)

- 237 employees left (16.12% of the workforce)
- Average monthly income of employees who left: ₹4,787
- Using the standard 1.5x-2x annual salary replacement cost multiplier (recruiting, onboarding, lost
  productivity — an industry-standard estimate, not a project-specific guess):
  - **Total estimated annual cost of attrition: ₹2.04 crore – ₹2.72 crore**

This is the number that turns this from "a data project" into "a business problem worth solving."

---

## 2. Who Is Actually At Risk (from the Week 4 Model)

The XGBoost model scored every currently active employee. **211 employees are flagged High Risk**
(predicted attrition probability ≥60%). This isn't a guess — it's model output on real employee data.

**Where they're concentrated:**
| Department | High-Risk Count |
|---|---|
| Research & Development | 114 |
| Sales | 87 |
| Human Resources | 10 |

**By job role (top 3):**
| Role | High-Risk Count |
|---|---|
| Laboratory Technician | 61 |
| Sales Executive | 54 |
| Research Scientist | 35 |

**What characterizes this group:**
- 112 of 211 (53%) work overtime — consistent with Week 1's overtime finding
- Average satisfaction score: 2.47 (vs 2.72 company-wide) — lower engagement
- Average tenure: 4.7 years (vs 7.0 company-wide) — newer employees are more at-risk
- 139 of 211 (66%) have zero stock options — no equity-based retention incentive in place
- 109 of 211 (52%) are single — consistent with Week 1's marital status finding

---

## 3. Retention ROI Scenarios

Using the average High-Risk employee's income (₹4,725/month) and the 1.5x replacement cost multiplier:

| Scenario | Employees Retained | Estimated Annual Savings |
|---|---|---|
| Reduce High-Risk attrition by 10% | ~21 employees | ₹17.9 lakh |
| Reduce High-Risk attrition by 25% | ~53 employees | ₹44.9 lakh |
| Reduce High-Risk attrition by 50% | ~106 employees | ₹89.7 lakh |

Even a conservative 10% improvement in retention among this flagged group produces a real, quantifiable
return — this is the core pitch of the project: **the model doesn't just predict attrition, it identifies
where a retention budget would have the most impact.**

---

## 4. Concrete Recommendations

1. **Overtime policy review** — Overtime is the single strongest attrition driver found in Week 1
   (30.5% vs 10.4%) and appears in 53% of the current High-Risk group. Review workload distribution in
   Research & Development and Sales specifically, where overtime-driven risk is concentrated.

2. **Targeted stock option extension** — 66% of High-Risk employees have zero equity stake. Extending a
   basic stock option tier to this group specifically (rather than company-wide) is a low-cost, targeted
   retention lever.

3. **Early-tenure engagement program** — High-Risk employees average 4.7 years tenure vs 7.0 company-wide,
   confirming newer employees need more active retention attention, not just onboarding.

4. **Department-specific action, not a blanket policy** — Since 54% of High-Risk employees sit in
   Research & Development alone, a single company-wide retention policy would waste effort on
   low-risk departments (HR shows only 10 High-Risk employees). Recommend department-prioritized
   rollout: R&D and Sales first.

5. **Use the model as a live monitoring tool, not a one-time report** — Since this risk score can be
   recalculated any time new employee data is available, recommend HR re-run this scoring quarterly to
   catch newly at-risk employees early, rather than treating this as a single point-in-time report.

6. **Satisfaction-linked check-ins** — High-Risk employees average a lower satisfaction score (2.47 vs
   2.72). Simple, regular manager check-ins for employees scoring below this threshold could catch
   disengagement before it turns into attrition.

---

## 5. Future Scope (for Week 7 / closing slide)

- Automate this scoring pipeline to run on a live HRMS feed instead of a static CSV
- A/B test one of the above recommendations (e.g. overtime cap in R&D) and re-measure attrition after
  1-2 quarters to validate real-world impact
- Expand the model with additional real-world signals if available (manager ratings, engagement survey
  scores) beyond what this dataset currently includes
