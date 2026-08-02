"""SQL notes + live DuckDB query builder."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from utils import apply_css, callout, sql_run, get_data

import streamlit as st
import pandas as pd

st.set_page_config(page_title="SQL Notes — PyDE", page_icon="🗄️", layout="wide")
apply_css()

st.markdown('<div class="hero"><h1>🗄️ SQL — Complete Notes + Query Builder</h1>'
            '<p>DDL · DML · SELECT · JOINs · Subqueries · CTEs · Window Functions — Live DuckDB Runner</p></div>',
            unsafe_allow_html=True)

TOPICS = ["SQL Basics & DDL","SELECT — Core Syntax","WHERE — Filtering","JOINs",
          "GROUP BY & HAVING","ORDER BY & LIMIT","Subqueries","CTEs (WITH clause)",
          "Window Functions","String & Date Functions","NULL Handling",
          "SQL ↔ Pandas Equivalence","Live Query Builder"]

with st.sidebar:
    st.markdown("### 🗄️ SQL Topics")
    topic = st.radio("", TOPICS, label_visibility="collapsed")
    st.markdown("---")
    st.markdown("**Tables available:**")
    st.code("emp\ndept\nsales", language=None)

st.markdown(f"## {topic}")

# ── SQL Code block with live runner ────────────────────────────────────────
def sql_block(sql: str, notes: str = "", key: str = "q"):
    if notes:
        st.markdown(notes)
    col1, col2 = st.columns([2, 3])
    with col1:
        query = st.text_area("SQL:", value=sql.strip(), height=130, key=key)
        run = st.button("▶ Run SQL", key=f"run_{key}")
    with col2:
        if run:
            ok, result, err = sql_run(query)
            if ok:
                st.success(f"✅ {len(result)} rows returned")
                st.dataframe(result, use_container_width=True, height=200)
            else:
                st.markdown(f'<div class="err-box">❌ {err}</div>', unsafe_allow_html=True)
                if 'duckdb' in str(err).lower():
                    st.info("Install DuckDB: `pip install duckdb`")
        else:
            st.caption("← Run the query to see results")

emp, dept, sales = get_data()

# ══════════════════════════════════════════════════════════════════════════════
if topic == "SQL Basics & DDL":
    st.markdown("""
## SQL Categories

| Category | Commands | Purpose |
|----------|----------|---------|
| **DDL** | CREATE, ALTER, DROP, TRUNCATE | Define structure |
| **DML** | INSERT, UPDATE, DELETE | Modify data |
| **DQL** | SELECT | Query data |
| **DCL** | GRANT, REVOKE | Permissions |
| **TCL** | COMMIT, ROLLBACK, SAVEPOINT | Transactions |

## DDL — Data Definition Language
""")
    st.code("""
-- CREATE TABLE
CREATE TABLE employees (
    emp_id    INTEGER PRIMARY KEY,
    name      VARCHAR(100) NOT NULL,
    dept      VARCHAR(50),
    salary    DECIMAL(10,2),
    years     INTEGER DEFAULT 0,
    city      VARCHAR(50),
    joined    DATE,
    CONSTRAINT chk_salary CHECK (salary > 0)
);

-- CREATE with FOREIGN KEY
CREATE TABLE departments (
    dept_id   INTEGER PRIMARY KEY,
    dept_name VARCHAR(50) UNIQUE NOT NULL,
    budget    DECIMAL(15,2),
    head_id   INTEGER REFERENCES employees(emp_id)
);

-- CREATE INDEX
CREATE INDEX idx_dept ON employees(dept);
CREATE UNIQUE INDEX idx_email ON employees(email);

-- ALTER TABLE
ALTER TABLE employees ADD COLUMN email VARCHAR(100);
ALTER TABLE employees DROP COLUMN email;
ALTER TABLE employees RENAME COLUMN years TO tenure;
ALTER TABLE employees ALTER COLUMN salary SET DEFAULT 50000;

-- TRUNCATE (remove all rows, keep structure)
TRUNCATE TABLE employees;

-- DROP
DROP TABLE IF EXISTS employees CASCADE;
DROP INDEX idx_dept;

-- DML
INSERT INTO employees (emp_id, name, dept, salary) VALUES (1, 'Alice', 'Eng', 95000);
INSERT INTO employees VALUES (2, 'Bob', 'HR', 65000, 3, 'LA', '2021-06-15');

UPDATE employees SET salary = salary * 1.10 WHERE dept = 'Engineering';
UPDATE employees SET city = 'Remote', salary = 55000 WHERE emp_id = 5;

DELETE FROM employees WHERE years < 1;
DELETE FROM employees WHERE emp_id IN (SELECT emp_id FROM to_archive);
""", language="sql")

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "SELECT — Core Syntax":
    st.markdown("""
## SELECT Query Structure
```sql
SELECT  [DISTINCT] columns / expressions / *
FROM    table_name / subquery / CTE
WHERE   row_filter_condition
GROUP BY grouping_columns
HAVING  group_filter_condition
ORDER BY column [ASC|DESC]
LIMIT   n  OFFSET  skip
```
**Logical execution order** (not written order):
`FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT`
""")
    sql_block("SELECT * FROM emp", key="sel_all")
    sql_block("SELECT name, dept, salary FROM emp", key="sel_cols")
    sql_block("SELECT DISTINCT dept FROM emp ORDER BY dept", key="sel_dist")
    sql_block("""
SELECT
    name,
    dept,
    salary,
    ROUND(salary / 12.0, 2)   AS monthly_salary,
    salary * 0.10              AS annual_bonus,
    UPPER(dept)                AS dept_upper,
    LENGTH(name)               AS name_length
FROM emp
ORDER BY salary DESC
LIMIT 5
""", key="sel_expr")
    sql_block("""
-- COUNT, SUM, AVG, MIN, MAX aggregate functions
SELECT
    COUNT(*)                AS total_employees,
    COUNT(DISTINCT dept)    AS unique_departments,
    SUM(salary)             AS total_payroll,
    AVG(salary)             AS avg_salary,
    MIN(salary)             AS min_salary,
    MAX(salary)             AS max_salary
FROM emp
""", key="sel_agg")

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "WHERE — Filtering":
    sql_block("SELECT name, dept, salary FROM emp WHERE dept = 'Engineering'",
              "**Basic equality:**", key="wh1")
    sql_block("SELECT name, salary FROM emp WHERE salary > 80000", key="wh2")
    sql_block("SELECT name, salary, years FROM emp WHERE salary BETWEEN 65000 AND 90000",
              "**BETWEEN (inclusive):**", key="wh3")
    sql_block("SELECT name, dept FROM emp WHERE dept IN ('Engineering','Finance')",
              "**IN list:**", key="wh4")
    sql_block("""
-- Multiple conditions with AND / OR / NOT
SELECT name, dept, salary, years FROM emp
WHERE dept = 'Engineering'
  AND salary > 85000
  AND years >= 5
""", key="wh5")
    sql_block("""
SELECT name, dept, salary FROM emp
WHERE NOT dept = 'HR'
  AND (salary > 90000 OR years > 7)
""", key="wh6")
    sql_block("""
-- String pattern matching with LIKE
-- % = any chars    _ = exactly one char
SELECT name, city FROM emp WHERE city LIKE 'N%'
""", key="wh7")
    sql_block("""
-- NULL comparison (never use = NULL)
SELECT name, dept FROM emp WHERE city IS NOT NULL
""", key="wh8")
    callout("Never use <code>= NULL</code> — always use <code>IS NULL</code> or <code>IS NOT NULL</code>", "warn")

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "JOINs":
    st.markdown("""
## Types of Joins

| Join Type | Returns |
|-----------|---------|
| `INNER JOIN` | Only matching rows from both tables |
| `LEFT JOIN` | All left rows + matched right rows (null if no match) |
| `RIGHT JOIN` | All right rows + matched left rows (null if no match) |
| `FULL OUTER JOIN` | All rows from both tables |
| `CROSS JOIN` | Cartesian product (every combination) |
| `SELF JOIN` | Join table with itself |
""")
    sql_block("""
-- INNER JOIN — only employees with matching dept
SELECT e.name, e.dept, e.salary, d.budget
FROM emp e
INNER JOIN dept d ON e.dept = d.dept_name
ORDER BY d.budget DESC
""", key="j_inner")
    sql_block("""
-- LEFT JOIN — all employees, NULL budget if dept not in dept table
SELECT e.name, e.dept, e.salary, d.budget, d.head_id
FROM emp e
LEFT JOIN dept d ON e.dept = d.dept_name
""", key="j_left")
    sql_block("""
-- Multiple JOINs
SELECT e.name, e.salary, d.budget,
       d.budget / NULLIF(COUNT(*) OVER (PARTITION BY d.dept_name), 0) AS budget_per_person
FROM emp e
LEFT JOIN dept d ON e.dept = d.dept_name
ORDER BY e.salary DESC
""", key="j_multi")
    sql_block("""
-- SELF JOIN — find employees in the same city
SELECT a.name AS emp1, b.name AS emp2, a.city
FROM emp a
JOIN emp b ON a.city = b.city AND a.emp_id < b.emp_id
ORDER BY a.city, a.name
""", key="j_self")

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "GROUP BY & HAVING":
    sql_block("""
SELECT dept, COUNT(*) AS headcount, ROUND(AVG(salary),0) AS avg_salary
FROM emp
GROUP BY dept
ORDER BY avg_salary DESC
""", key="grp1")
    sql_block("""
-- Multiple aggregations
SELECT
    dept,
    COUNT(*)              AS headcount,
    ROUND(AVG(salary),0)  AS avg_salary,
    MAX(salary)           AS max_salary,
    MIN(salary)           AS min_salary,
    SUM(salary)           AS total_payroll
FROM emp
GROUP BY dept
ORDER BY total_payroll DESC
""", key="grp2")
    sql_block("""
-- Group by multiple columns
SELECT dept, city, COUNT(*) AS cnt, ROUND(AVG(salary),0) AS avg_sal
FROM emp
GROUP BY dept, city
ORDER BY dept, avg_sal DESC
""", key="grp3")
    sql_block("""
-- HAVING — filter after grouping (like WHERE for groups)
SELECT dept, COUNT(*) AS headcount, ROUND(AVG(salary),0) AS avg_salary
FROM emp
GROUP BY dept
HAVING AVG(salary) > 70000 AND COUNT(*) >= 2
ORDER BY avg_salary DESC
""", "**HAVING = WHERE applied after GROUP BY**", key="grp4")
    sql_block("""
-- ROLLUP — subtotals and grand total
SELECT dept, city, COUNT(*) AS cnt
FROM emp
GROUP BY ROLLUP(dept, city)
ORDER BY dept NULLS LAST, city NULLS LAST
""", key="grp5")

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "ORDER BY & LIMIT":
    sql_block("""
SELECT name, dept, salary, years FROM emp
ORDER BY salary DESC, years DESC   -- multiple columns
""", key="ord1")
    sql_block("""
-- NULLS FIRST / LAST
SELECT name, city FROM emp
ORDER BY city NULLS LAST, name
""", key="ord2")
    sql_block("""
-- TOP N (LIMIT in most SQL dialects)
SELECT name, salary FROM emp ORDER BY salary DESC LIMIT 3
""", "**Top 3 earners:**", key="ord3")
    sql_block("""
-- Pagination with OFFSET
SELECT name, salary FROM emp ORDER BY emp_id LIMIT 3 OFFSET 3   -- page 2 (rows 4-6)
""", key="ord4")
    sql_block("""
-- Percent of total with ORDER BY
SELECT
    name, salary,
    ROUND(salary * 100.0 / SUM(salary) OVER (),2) AS pct_of_total
FROM emp
ORDER BY salary DESC
""", key="ord5")

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "Subqueries":
    sql_block("""
-- Scalar subquery — returns single value
SELECT name, salary,
       (SELECT AVG(salary) FROM emp) AS company_avg,
       salary - (SELECT AVG(salary) FROM emp) AS diff_from_avg
FROM emp
ORDER BY diff_from_avg DESC
""", key="sub1")
    sql_block("""
-- IN subquery
SELECT name, dept FROM emp
WHERE dept IN (
    SELECT dept_name FROM dept WHERE budget > 200000
)
""", key="sub2")
    sql_block("""
-- NOT IN subquery
SELECT name, dept FROM emp
WHERE dept NOT IN (
    SELECT dept_name FROM dept WHERE budget < 200000
)
""", key="sub3")
    sql_block("""
-- Correlated subquery — references outer query
SELECT e.name, e.dept, e.salary,
       (SELECT AVG(e2.salary) FROM emp e2 WHERE e2.dept = e.dept) AS dept_avg
FROM emp e
ORDER BY dept, salary DESC
""", "**Correlated subquery** runs once per outer row:", key="sub4")
    sql_block("""
-- EXISTS subquery
SELECT e.name, e.dept FROM emp e
WHERE EXISTS (
    SELECT 1 FROM dept d
    WHERE d.dept_name = e.dept AND d.budget > 300000
)
""", key="sub5")
    sql_block("""
-- Inline view / derived table
SELECT dept, avg_sal, RANK() OVER (ORDER BY avg_sal DESC) AS rank
FROM (
    SELECT dept, ROUND(AVG(salary),0) AS avg_sal
    FROM emp
    GROUP BY dept
) AS dept_stats
""", key="sub6")

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "CTEs (WITH clause)":
    callout("CTEs (Common Table Expressions) improve readability by naming subqueries. They run inline, same performance as subqueries (in most DBs).", "note")
    sql_block("""
-- Basic CTE
WITH dept_summary AS (
    SELECT dept, COUNT(*) AS cnt, ROUND(AVG(salary),0) AS avg_sal
    FROM emp GROUP BY dept
)
SELECT * FROM dept_summary ORDER BY avg_sal DESC
""", key="cte1")
    sql_block("""
-- Multiple CTEs
WITH
dept_stats AS (
    SELECT dept, ROUND(AVG(salary),0) AS avg_sal, MAX(salary) AS max_sal
    FROM emp GROUP BY dept
),
top_depts AS (
    SELECT dept FROM dept_stats WHERE avg_sal > 75000
)
SELECT e.name, e.dept, e.salary, d.avg_sal
FROM emp e
JOIN dept_stats d USING (dept)
WHERE e.dept IN (SELECT dept FROM top_depts)
ORDER BY e.dept, e.salary DESC
""", key="cte2")
    sql_block("""
-- CTE vs subquery — same result, cleaner code
-- Equivalent: salary above dept average
WITH dept_avg AS (
    SELECT dept, AVG(salary) AS avg_sal FROM emp GROUP BY dept
)
SELECT e.name, e.dept, e.salary,
       ROUND(d.avg_sal,0) AS dept_avg,
       ROUND(e.salary - d.avg_sal, 0) AS diff
FROM emp e
JOIN dept_avg d USING (dept)
WHERE e.salary > d.avg_sal
ORDER BY diff DESC
""", key="cte3")

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "Window Functions":
    callout("Window functions compute values over a <b>set of rows related to the current row</b> — like GROUP BY but without collapsing rows.", "note")
    st.markdown("""
```sql
function_name() OVER (
    [PARTITION BY column]   -- groups (like GROUP BY but no collapse)
    [ORDER BY column]       -- row ordering within each partition
    [ROWS/RANGE BETWEEN ...]-- frame specification
)
```
""")
    sql_block("""
-- Ranking functions
SELECT
    name, dept, salary,
    ROW_NUMBER()   OVER (PARTITION BY dept ORDER BY salary DESC) AS row_num,
    RANK()         OVER (PARTITION BY dept ORDER BY salary DESC) AS rank,
    DENSE_RANK()   OVER (PARTITION BY dept ORDER BY salary DESC) AS dense_rank,
    NTILE(3)       OVER (ORDER BY salary DESC) AS tertile
FROM emp
ORDER BY dept, rank
""", key="win_rank")
    sql_block("""
-- Running totals & moving averages
SELECT
    name, salary, years,
    SUM(salary)  OVER (ORDER BY years)                               AS running_total,
    AVG(salary)  OVER (ORDER BY years ROWS BETWEEN 1 PRECEDING AND CURRENT ROW) AS moving_avg_2,
    AVG(salary)  OVER ()                                             AS overall_avg,
    ROUND(salary * 100.0 / SUM(salary) OVER (), 2)                   AS pct_of_total
FROM emp
ORDER BY years
""", key="win_run")
    sql_block("""
-- LAG and LEAD — access previous/next rows
SELECT
    name, dept, salary, years,
    LAG(salary)  OVER (PARTITION BY dept ORDER BY years) AS prev_salary,
    LEAD(salary) OVER (PARTITION BY dept ORDER BY years) AS next_salary,
    salary - LAG(salary) OVER (PARTITION BY dept ORDER BY years) AS change
FROM emp
ORDER BY dept, years
""", key="win_lag")
    sql_block("""
-- FIRST_VALUE / LAST_VALUE / NTH_VALUE
SELECT
    name, dept, salary,
    FIRST_VALUE(salary) OVER (PARTITION BY dept ORDER BY salary DESC) AS highest_in_dept,
    LAST_VALUE(salary)  OVER (PARTITION BY dept ORDER BY salary DESC
                              ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) AS lowest_in_dept
FROM emp
ORDER BY dept, salary DESC
""", key="win_fv")

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "String & Date Functions":
    sql_block("""
SELECT
    name,
    UPPER(name)                   AS upper_name,
    LOWER(dept)                   AS lower_dept,
    LENGTH(name)                  AS name_len,
    SUBSTRING(name, 1, 3)         AS first3,
    CONCAT(name, ' @ ', city)     AS label,
    REPLACE(dept, 'Engineering', 'Eng') AS dept_abbr,
    TRIM('  spaces  ')            AS trimmed,
    LPAD(CAST(emp_id AS VARCHAR), 4, '0') AS padded_id
FROM emp
""", "**String functions:**", key="str_sql")
    sql_block("""
-- Date functions (DuckDB/PostgreSQL)
SELECT
    name,
    joined,
    YEAR(joined)                          AS hire_year,
    MONTH(joined)                         AS hire_month,
    DATE_DIFF('year', joined, TODAY())    AS tenure_years,
    DATE_ADD(joined, INTERVAL '90' DAY)   AS probation_end,
    STRFTIME(joined, '%B %Y')             AS formatted_date
FROM emp
ORDER BY joined
""", "**Date functions:**", key="dt_sql")
    sql_block("""
-- CASE WHEN — conditional logic
SELECT
    name, salary,
    CASE
        WHEN salary >= 100000 THEN 'Top Tier'
        WHEN salary >= 80000  THEN 'Senior'
        WHEN salary >= 65000  THEN 'Mid'
        ELSE                       'Junior'
    END AS salary_band,
    CASE dept
        WHEN 'Engineering' THEN 'Tech'
        WHEN 'Finance'     THEN 'Business'
        ELSE 'Other'
    END AS dept_category
FROM emp
ORDER BY salary DESC
""", "**CASE WHEN:**", key="case_sql")

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "NULL Handling":
    sql_block("""
-- IS NULL / IS NOT NULL
SELECT name, city FROM emp WHERE city IS NULL
""", key="null1")
    sql_block("""
-- COALESCE — return first non-null value
SELECT
    name,
    city,
    COALESCE(city, 'Remote')            AS city_or_remote,
    COALESCE(NULL, NULL, 'fallback')    AS fallback_demo
FROM emp
""", key="null2")
    sql_block("""
-- NULLIF — returns NULL if both args equal (useful to avoid division by zero)
SELECT
    dept,
    COUNT(*) AS cnt,
    SUM(salary) / NULLIF(COUNT(*), 0) AS safe_avg   -- no division by zero
FROM emp
GROUP BY dept
""", key="null3")
    sql_block("""
-- NULL in aggregates — NULL values are ignored by default
SELECT
    COUNT(*)     AS total_rows,
    COUNT(city)  AS non_null_cities,   -- ignores NULLs
    AVG(salary)  AS avg_sal            -- also ignores NULLs
FROM emp
""", key="null4")

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "SQL ↔ Pandas Equivalence":
    rows = "".join(f"<tr><td style='color:#60a5fa;font-family:Fira Code,monospace;font-size:.78rem'>{s}</td>"
                   f"<td style='color:#34d399;font-family:Fira Code,monospace;font-size:.78rem'>{p}</td>"
                   f"<td style='color:#9ca3af;font-size:.75rem'>{d}</td></tr>"
        for s,p,d in [
        ("SELECT * FROM emp","emp","All rows"),
        ("SELECT name, salary FROM emp","emp[['name','salary']]","Select columns"),
        ("SELECT DISTINCT dept FROM emp","emp['dept'].unique()","Unique values"),
        ("SELECT COUNT(*) FROM emp","len(emp) / emp.shape[0]","Row count"),
        ("SELECT TOP 5 * FROM emp","emp.head(5)","First 5"),
        ("WHERE dept = 'Engineering'","emp[emp['dept']=='Engineering']","Equality filter"),
        ("WHERE salary > 80000","emp[emp['salary']>80000]","Numeric filter"),
        ("WHERE salary BETWEEN 65k AND 90k","emp[emp['salary'].between(65000,90000)]","Range"),
        ("WHERE dept IN ('Eng','HR')","emp[emp['dept'].isin(['Engineering','HR'])]","In list"),
        ("WHERE name LIKE 'A%'","emp[emp['name'].str.startswith('A')]","Starts with"),
        ("WHERE name LIKE '%li%'","emp[emp['name'].str.contains('li')]","Contains"),
        ("WHERE A AND B","emp[(cond_a) & (cond_b)]","AND condition"),
        ("WHERE A OR B","emp[(cond_a) | (cond_b)]","OR condition"),
        ("WHERE NOT A","emp[~cond_a]","NOT condition"),
        ("WHERE col IS NULL","emp[emp['col'].isna()]","NULL check"),
        ("GROUP BY dept","emp.groupby('dept')","Group by"),
        ("COUNT(*)","emp.groupby(...).size()","Count rows"),
        ("AVG(salary)","...['salary'].mean()","Average"),
        ("SUM(salary)","...['salary'].sum()","Sum"),
        ("MAX(salary)","...['salary'].max()","Maximum"),
        ("ORDER BY salary DESC","emp.sort_values('salary',ascending=False)","Sort"),
        ("LIMIT 5","emp.head(5)","First 5 rows"),
        ("LIMIT 5 OFFSET 10","emp.iloc[10:15]","Pagination"),
        ("INNER JOIN dept ON dept=dept_name","pd.merge(emp,dept,left_on='dept',right_on='dept_name')","Inner join"),
        ("LEFT JOIN","pd.merge(...,how='left')","Left join"),
        ("UNION ALL","pd.concat([df1,df2],ignore_index=True)","Stack rows"),
        ("COALESCE(col, 'default')","df['col'].fillna('default')","Fill null"),
        ("CASE WHEN sal>=90k THEN 'S'","pd.cut() or np.where()","Categorize"),
        ("ROW_NUMBER() OVER (ORDER BY sal)","df['salary'].rank(method='first')","Rank"),
        ("LAG(salary) OVER (...)","df['salary'].shift(1)","Previous row"),
        ("SUM() OVER (ORDER BY ...)","df['salary'].expanding().sum()","Running sum"),
        ("AVG() OVER (ROWS 2 PRECEDING)","df['salary'].rolling(3).mean()","Moving avg"),
    ])
    st.markdown(f"""<table class='eq-table'>
        <tr><th>SQL</th><th>Pandas</th><th>Description</th></tr>{rows}
    </table>""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "Live Query Builder":
    st.markdown("""
Write any SQL against the pre-loaded tables and see results instantly.
**Available tables:** `emp`, `dept`, `sales`
""")
    col1, col2 = st.columns([1,2])
    with col1:
        st.markdown("**📂 Table schemas:**")
        st.caption("emp")
        st.dataframe(pd.DataFrame({'column': emp.columns, 'dtype': [str(d) for d in emp.dtypes]}),
                     hide_index=True, height=240)
        st.caption("dept")
        st.dataframe(pd.DataFrame({'column': dept.columns, 'dtype': [str(d) for d in dept.dtypes]}),
                     hide_index=True, height=160)
        st.caption("sales")
        st.dataframe(pd.DataFrame({'column': sales.columns, 'dtype': [str(d) for d in sales.dtypes]}),
                     hide_index=True, height=200)

    with col2:
        st.markdown("**🚀 SQL Editor**")
        QUERIES = {
            "Basic SELECT":         "SELECT * FROM emp ORDER BY salary DESC",
            "Dept summary":         "SELECT dept,COUNT(*) AS cnt,ROUND(AVG(salary),0) AS avg_sal FROM emp GROUP BY dept ORDER BY avg_sal DESC",
            "JOIN example":         "SELECT e.name,e.dept,e.salary,d.budget FROM emp e LEFT JOIN dept d ON e.dept=d.dept_name ORDER BY salary DESC",
            "Window function":      "SELECT name,dept,salary,RANK() OVER (PARTITION BY dept ORDER BY salary DESC) AS dept_rank FROM emp",
            "CTE example":          "WITH avg AS (SELECT dept,AVG(salary) AS avg_sal FROM emp GROUP BY dept)\nSELECT e.name,e.dept,e.salary,ROUND(a.avg_sal,0) AS dept_avg FROM emp e JOIN avg a USING (dept) WHERE e.salary>a.avg_sal",
            "Sales analysis":       "SELECT product,region,SUM(amount) AS revenue,SUM(qty) AS units FROM sales GROUP BY product,region ORDER BY revenue DESC",
            "Top earner per dept":  "SELECT * FROM (SELECT name,dept,salary,RANK() OVER (PARTITION BY dept ORDER BY salary DESC) AS r FROM emp) WHERE r=1",
        }
        preset = st.selectbox("Quick query:", ["— pick a preset —"] + list(QUERIES.keys()))
        default_sql = QUERIES.get(preset, "SELECT * FROM emp LIMIT 5")

        user_sql = st.text_area("Write your SQL:", value=default_sql, height=180, key="qb_main")

        col_run, col_hist = st.columns([1,3])
        with col_run:
            run_btn = st.button("▶ Run Query", type="primary")

        if run_btn:
            ok, result, err = sql_run(user_sql)
            if ok:
                st.success(f"✅ {len(result)} rows · {len(result.columns)} columns")
                st.dataframe(result, use_container_width=True)

                # Show Pandas equivalent hint
                from utils import sql_run as _
                import re
                if 'GROUP BY' in user_sql.upper():
                    st.caption("💡 Pandas equivalent: `.groupby('...').agg(...)`")
                elif 'JOIN' in user_sql.upper():
                    st.caption("💡 Pandas equivalent: `pd.merge(df1, df2, on='key')`")
                elif 'WHERE' in user_sql.upper():
                    st.caption("💡 Pandas equivalent: `df[df['col'] condition]`")
                elif 'RANK()' in user_sql.upper() or 'OVER' in user_sql.upper():
                    st.caption("💡 Pandas equivalent: `.rank()` or `.groupby().transform('rank')`")

                # Download button
                csv = result.to_csv(index=False)
                st.download_button("⬇ Download CSV", csv, "query_result.csv", "text/csv")
            else:
                st.markdown(f'<div class="err-box">❌ SQL Error:<br>{err}</div>',
                            unsafe_allow_html=True)
