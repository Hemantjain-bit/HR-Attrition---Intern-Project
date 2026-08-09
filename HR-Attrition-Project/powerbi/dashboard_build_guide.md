# Week 5 — Power BI Dashboard Build Guide

Follow this top to bottom in Power BI Desktop. Every DAX formula below is written for you to copy-paste
exactly — just create a new measure and paste it in.

**Data file to use:** `data/cleaned/hr_powerbi_ready.csv` (this is your Week 1-4 cleaned data +
real model risk scores added — 1,470 employees, 36 columns)

---

## Part 1 — Load the Data

1. Open Power BI Desktop → **Home → Get Data → Text/CSV**
2. Select `hr_powerbi_ready.csv`
3. Click **Transform Data** (not Load directly) to open Power Query Editor
4. Check column types:
   - `EmployeeID` → Whole Number
   - `MonthlyIncome`, `Age`, `DistanceFromHome`, `YearsAtCompany` → Whole Number
   - `AttritionRiskScore` → Decimal Number
   - Everything else text-based (Department, JobRole, etc.) → Text
5. Click **Close & Apply**

---

## Part 2 — DAX Measures

Go to **Modeling → New Measure** for each of these. Create them one at a time.

### Measure 1: Total Employees
```dax
Total Employees = COUNTROWS(hr_powerbi_ready)
```

### Measure 2: Attrition Count
```dax
Attrition Count = CALCULATE(COUNTROWS(hr_powerbi_ready), hr_powerbi_ready[Attrition] = "Yes")
```

### Measure 3: Attrition Rate (%)
```dax
Attrition Rate % = DIVIDE([Attrition Count], [Total Employees], 0) * 100
```

### Measure 4: Average Monthly Income
```dax
Avg Monthly Income = AVERAGE(hr_powerbi_ready[MonthlyIncome])
```

### Measure 5: Average Tenure (Years)
```dax
Avg Tenure Years = AVERAGE(hr_powerbi_ready[YearsAtCompany])
```

### Measure 6: High Risk Employee Count
```dax
High Risk Count = CALCULATE(COUNTROWS(hr_powerbi_ready), hr_powerbi_ready[RiskTier] = "High")
```

### Measure 7: Estimated Attrition Cost (Retention ROI — uses 1.5x salary multiplier)
```dax
Est Attrition Cost =
CALCULATE(
    SUMX(hr_powerbi_ready, hr_powerbi_ready[MonthlyIncome] * 12 * 1.5),
    hr_powerbi_ready[Attrition] = "Yes"
)
```
This will compute to approximately **₹2.77 crore (₹27.7M)** based on your actual data — this is a real
number you calculated, not a placeholder.

### Measure 8: Potential Savings (if High-Risk attrition reduced by 25%)
```dax
Potential Savings 25pct =
CALCULATE(
    SUMX(hr_powerbi_ready, hr_powerbi_ready[MonthlyIncome] * 12 * 1.5),
    hr_powerbi_ready[RiskTier] = "High"
) * 0.25
```

---

## Part 3 — Build Page 1: Overview

1. **Insert → New Page**, rename to "Overview"
2. Add 4 **Card** visuals (Insert → Card):
   - Card 1: `[Total Employees]`
   - Card 2: `[Attrition Rate %]`
   - Card 3: `[Avg Monthly Income]`
   - Card 4: `[High Risk Count]`
3. Add a **Clustered Bar Chart**: Axis = `Department`, Values = `[Attrition Rate %]`
4. Add a **Line Chart**: Axis = `YearsAtCompany`, Values = `[Total Employees]` (shows tenure distribution)

---

## Part 4 — Build Page 2: Department & Role Drill-Down

1. **Insert → New Page**, rename to "Department Drill-Down"
2. Add a **Matrix visual**: Rows = `Department`, then drag `JobRole` below it (this creates the drill-down
   hierarchy — Power BI auto-nests it)
   - Values: `[Total Employees]`, `[Attrition Rate %]`, `[Avg Monthly Income]`
3. Add **Slicers** (Insert → Slicer) for: `Department`, `JobRole`, `OverTime`, `MaritalStatus`
4. Right-click the Matrix → enable **Drill Down** so clicking a department expands to show job roles

---

## Part 5 — Build Page 3: Attrition Risk View (uses your Week 4 model output)

1. **Insert → New Page**, rename to "Attrition Risk"
2. Add a **Donut Chart**: Legend = `RiskTier`, Values = `[Total Employees]`
   (Should show roughly: Low 1,237 / Medium 22 / High 211 based on your real model output)
3. Add a **Table visual** filtered to `RiskTier = High`: columns = `EmployeeID`, `Department`, `JobRole`,
   `AttritionRiskScore`, `OverTime`, `YearsAtCompany`
   - Sort by `AttritionRiskScore` descending — this becomes your "who to focus on first" list
4. Add a **Slicer** for `RiskTier` so you can click to filter the whole page live during your demo

---

## Part 6 — Build Page 4: Compensation & ROI

1. **Insert → New Page**, rename to "Retention ROI"
2. Add 2 **Card** visuals: `[Est Attrition Cost]` and `[Potential Savings 25pct]`
3. Add a **Box and Whisker or Clustered Column**: Axis = `Attrition`, Values = `Avg Monthly Income`
4. Add a short **Text Box**: "At an estimated 1.5x salary replacement cost, current attrition costs
   approximately ₹2.77 crore annually. Reducing attrition among the 211 High-Risk employees by 25% could
   save approximately ₹[value from card]."

---

## Part 7 — Final Touches

1. Add a consistent color theme: **View → Themes** → pick one clean theme, apply to all pages
2. Add page navigation buttons (Insert → Buttons → Blank, link each to a page) so you can click between
   pages smoothly during your live demo instead of using the page tabs
3. Rename the file to `HR_Attrition_Dashboard.pbix` and save it into your project's `powerbi/` folder

---

## What to Say During the Live Demo (rough script)

1. "This Overview page shows we have 1,470 employees with a 16.12% attrition rate" *(click through cards)*
2. "Here I can drill into any department — let's click Sales" *(demonstrate the matrix drill-down)*
3. "This page uses the machine learning model from Week 4 — it's not just historical data, it's predicting
   which currently active employees are at risk. We have 211 flagged as High Risk" *(click the RiskTier
   slicer to filter live)*
4. "Based on a standard 1.5x salary replacement cost, current attrition costs the company roughly ₹2.77
   crore a year. If we focus retention efforts on just the High-Risk group and reduce their attrition by
   25%, that's a meaningful, quantifiable saving."

---

## Files this week produces
- `data/cleaned/hr_powerbi_ready.csv` — the dataset to load (already generated for you)
- `powerbi/HR_Attrition_Dashboard.pbix` — **you build and save this yourself following the steps above**
- `powerbi/dashboard_build_guide.md` — this file
