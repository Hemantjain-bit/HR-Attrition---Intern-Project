# SQL Layer — Week 2

## What was built
1. **Star schema** (`schema.sql`) — one fact table + 3 dimension tables, kept simple
2. **Loader script** (`load_to_sql.py`) — loads the Week 1 cleaned CSV into a SQLite database
3. **11 business queries** (`business_queries.sql`) — answer real HR questions using the schema
4. **Real results** for every query, saved in `query_results.txt`

## Schema
- `fact_employee_attrition` — one row per employee (attrition, income, satisfaction, tenure, etc.)
- `dim_department` — Sales / Research & Development / Human Resources
- `dim_jobrole` — the 9 job roles in the dataset
- `dim_education` — 5 education levels

Kept to a simple star schema (one fact, three dims) — enough to show relational modeling without
over-engineering for a project this size.

## Queries & What They Answer (with real results)

| # | Question | Key Result |
|---|---|---|
| Q1 | What's the overall attrition rate? | 16.12% (237 of 1,470) |
| Q2 | Which department loses the most people? | Sales highest (20.63%), R&D lowest (13.84%) |
| Q3 | Which job role loses the most people? | Sales Representative highest (39.76%) |
| Q4 | How does tenure vary by role? | Managers stay longest (14.4 yrs avg), Sales Reps shortest (2.9 yrs) |
| Q5 | Does overtime affect attrition? | Yes — 30.53% (overtime) vs 10.44% (no overtime) |
| Q6 | Do people who leave earn less? | Yes — ₹4,787 avg vs ₹6,833 avg for those who stay |
| Q7 | Does marital status matter? | Single employees attrite most (25.53%) |
| Q8 | Does low job satisfaction drive attrition? | 66 of 237 leavers rated satisfaction at the lowest level (1) |
| Q9 | How does pay rank within a department? | Window function ranks every employee's salary against peers in the same department |
| Q10 | Does commute distance matter? | Employees who left commuted further on average (10.6 vs 8.9) |
| Q11 (extra) | Who's at risk of leaving next? | 16 currently-active employees flagged — low satisfaction + overtime + ≤2 years tenure |

## Why Q11 was added
This wasn't in the original plan but is a natural extension: instead of only explaining *why* people
already left, it applies the same logic to **currently active employees** to flag who might leave next.
This is the kind of proactive insight that connects directly to the retention/ROI work planned for
Week 6 — these 16 employees are a concrete, named starting point for a retention strategy, not just an
abstract "reduce attrition by X%" statement.

## How to run this yourself
```bash
cd sql
python3 load_to_sql.py      # builds hr_attrition.db from the cleaned Week 1 data
python3 run_queries.py      # runs all 11 queries, prints + saves results
```

## Files in this folder
- `schema.sql` — table definitions
- `load_to_sql.py` — loads CSV into SQLite following the schema
- `business_queries.sql` — the 11 queries, each commented
- `run_queries.py` — runs every query and saves results
- `query_results.txt` — actual output from running the queries
- `hr_attrition.db` — the SQLite database file itself
