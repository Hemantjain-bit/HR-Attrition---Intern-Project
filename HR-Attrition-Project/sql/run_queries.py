import sqlite3
import pandas as pd

conn = sqlite3.connect('hr_attrition.db')

with open('business_queries.sql', 'r') as f:
    content = f.read()

# Split into individual queries by the "-- Q" comment markers
import re
queries = re.split(r'(?=-- Q\d+)', content)
queries = [q.strip() for q in queries if q.strip().startswith('-- Q')]

output_lines = []
for q in queries:
    title = q.split('\n')[0].replace('-- ', '')
    sql = '\n'.join([line for line in q.split('\n') if not line.strip().startswith('--')])
    output_lines.append(f"### {title}\n")
    try:
        result = pd.read_sql_query(sql, conn)
        output_lines.append(result.to_string(index=False))
    except Exception as e:
        output_lines.append(f"ERROR: {e}")
    output_lines.append("\n")

full_output = "\n".join(output_lines)
print(full_output)

with open('query_results.txt', 'w') as f:
    f.write(full_output)

conn.close()
