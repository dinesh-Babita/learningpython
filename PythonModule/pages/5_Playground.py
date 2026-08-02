"""Full-featured Python/Pandas/SQL playground — runs on your local machine."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from utils import apply_css, run_code, sql_run, get_suggestions, get_data

import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Playground — PyDE",
    page_icon="🎮",
    layout="wide",
    initial_sidebar_state="expanded",
)
apply_css()

st.markdown("""
<style>
/* Full-width editor area */
.stTextArea textarea { min-height:380px !important; font-size:14px !important; }
.run-btn button { background:linear-gradient(135deg,#22c55e,#16a34a) !important;
                  color:white !important; font-weight:700 !important; border:none !important;
                  padding:10px 28px !important; border-radius:8px !important; font-size:1rem !important; }
</style>
""", unsafe_allow_html=True)

emp, dept, sales = get_data()

# ─── CODE SNIPPETS ─────────────────────────────────────────────────────────
SNIPPETS = {
    "🔢 Python — Hello World": """
# Basic Python
name = "Data Engineer"
print(f"Hello, {name}!")

# List comprehension
squares = [x**2 for x in range(1, 6)]
print("Squares:", squares)

# Dict comprehension
word_lengths = {w: len(w) for w in ["python", "pandas", "spark", "sql"]}
print("Word lengths:", word_lengths)
""",
    "📊 Pandas — Explore emp": """
# Pre-loaded: emp, dept, sales
print("=== Employee Dataset ===")
print(emp.head())
print(f"\\nShape: {emp.shape}")
print(f"\\nData types:")
print(emp.dtypes)
print(f"\\nStats:")
print(emp.describe())
""",
    "📊 Pandas — Filter & Select": """
# Filter Engineering employees with salary > 85k
result = emp[
    (emp['dept'] == 'Engineering') &
    (emp['salary'] > 85000)
][['name','salary','years']]
print("Senior Engineers:")
print(result)

# Select multiple conditions
mid = emp[emp['salary'].between(65000, 90000)]
print(f"\\nMid-range earners: {len(mid)}")
print(mid[['name','dept','salary']].to_string(index=False))
""",
    "📊 Pandas — GroupBy": """
# Department summary
summary = emp.groupby('dept').agg(
    headcount   = ('name',   'count'),
    avg_salary  = ('salary', 'mean'),
    max_salary  = ('salary', 'max'),
    total_payroll = ('salary', 'sum'),
    avg_years   = ('years',  'mean'),
).round(0).reset_index()

print("Department Summary:")
print(summary.sort_values('avg_salary', ascending=False).to_string(index=False))
""",
    "📊 Pandas — Merge & Join": """
# Join emp with dept
merged = emp.merge(dept, left_on='dept', right_on='dept_name')
print("Emp with budget info:")
print(merged[['name','dept','salary','budget']].head())

# Top 3 earners with dept budget
top3 = merged.nlargest(3, 'salary')[['name','dept','salary','budget']]
print("\\nTop 3 with budget:")
print(top3.to_string(index=False))
""",
    "📊 Pandas — Window/Rank": """
# Rank employees within each department
df = emp.copy()
df['dept_rank'] = df.groupby('dept')['salary'].rank(
    ascending=False, method='dense'
).astype(int)

# Running total within dept (by years)
df = df.sort_values(['dept','years'])
df['running_sal'] = df.groupby('dept')['salary'].cumsum()

print(df[['name','dept','salary','dept_rank','running_sal']]
      .sort_values(['dept','dept_rank'])
      .to_string(index=False))
""",
    "📊 Pandas — Pivot Table": """
# Pivot: average salary by dept and city
pivot = emp.pivot_table(
    index='dept',
    columns='city',
    values='salary',
    aggfunc='mean',
    fill_value=0,
    margins=True
).round(0)
print("Avg Salary by Dept & City:")
print(pivot)
""",
    "📊 Pandas — Missing Data": """
import numpy as np

# Simulate missing values
df = emp.copy().astype(object)
df.loc[2, 'salary'] = np.nan
df.loc[5, 'city']   = np.nan

print("Missing values:", df.isna().sum().to_dict())
print(f"Total NaN: {df.isna().sum().sum()}")

# Fill strategies
df['salary'] = df['salary'].fillna(df['salary'].median())
df['city']   = df['city'].fillna('Unknown')

print("\\nAfter fillna:")
print(df[['name','salary','city']].to_string(index=False))
""",
    "📊 Pandas — String Ops": """
# String operations on name column
df = emp.copy()
df['name_upper']  = df['name'].str.upper()
df['first_letter'] = df['name'].str[0]
df['dept_code']   = df['dept'].str[:3].str.upper()
df['email']       = df['name'].str.lower() + '@company.com'
df['nyc_flag']    = df['city'].str.startswith('N')

print(df[['name','name_upper','first_letter','dept_code','email','nyc_flag']]
      .to_string(index=False))
""",
    "📊 Pandas — Date/Time": """
import pandas as pd

# Work with the 'joined' column
df = emp.copy()
now = pd.Timestamp.now()

df['hire_year']    = df['joined'].dt.year
df['hire_quarter'] = df['joined'].dt.quarter
df['tenure_days']  = (now - df['joined']).dt.days
df['tenure_years'] = (df['tenure_days'] / 365.25).round(1)

print(df[['name','joined','hire_year','hire_quarter','tenure_years']]
      .to_string(index=False))

# Monthly hire trend
monthly = df.set_index('joined').resample('YE')['name'].count()
print("\\nHires per year:"); print(monthly)
""",
    "🗄️ SQL — Basic SELECT": """
# SQL runs on emp, dept, sales tables
# Using DuckDB — full SQL support
query = '''
SELECT name, dept, salary,
       ROUND(salary/12.0, 2) AS monthly,
       CASE WHEN salary >= 90000 THEN 'Senior'
            WHEN salary >= 70000 THEN 'Mid'
            ELSE 'Junior' END AS level
FROM emp
ORDER BY salary DESC
'''
import sys; sys.path.insert(0, '..')
from utils import sql_run
ok, result, err = sql_run(query)
if ok:
    print(result.to_string(index=False))
else:
    print("SQL Error:", err)
""",
    "🗄️ SQL — Group By + Window": """
import sys; sys.path.insert(0, '..')
from utils import sql_run

query = '''
WITH dept_stats AS (
    SELECT dept, ROUND(AVG(salary),0) AS avg_sal
    FROM emp GROUP BY dept
)
SELECT e.name, e.dept, e.salary,
       d.avg_sal AS dept_avg,
       RANK() OVER (PARTITION BY e.dept ORDER BY e.salary DESC) AS dept_rank,
       ROUND(e.salary * 100.0 / SUM(e.salary) OVER (), 2) AS pct_of_total
FROM emp e JOIN dept_stats d USING (dept)
ORDER BY dept, dept_rank
'''
ok, result, err = sql_run(query)
if ok:
    print(result.to_string(index=False))
else:
    print("SQL Error:", err)
""",
    "⚡ PySpark — Quick Demo": """
try:
    from pyspark.sql import SparkSession
    import pyspark.sql.functions as F

    spark = SparkSession.builder.master("local[*]").appName("demo").getOrCreate()

    # Create from pandas
    import pandas as pd
    emp_spark = spark.createDataFrame(emp)

    print("Spark DataFrame:")
    emp_spark.show(5)

    # GroupBy
    summary = emp_spark.groupBy("dept").agg(
        F.count("name").alias("count"),
        F.avg("salary").alias("avg_sal")
    ).orderBy(F.desc("avg_sal"))
    summary.show()

    spark.stop()
except ImportError:
    print("PySpark not installed. Run: pip install pyspark")
    print("\\nShowing pandas equivalent:")
    print(emp.groupby('dept')['salary'].agg(['count','mean']).round(0))
""",
    "🔢 Python — OOP Example": """
class Employee:
    company = "TechCorp"

    def __init__(self, name: str, dept: str, salary: float, years: int):
        self.name   = name
        self.dept   = dept
        self.salary = salary
        self.years  = years

    @property
    def level(self) -> str:
        if self.salary >= 100000 and self.years >= 7: return "Principal"
        if self.salary >= 90000:  return "Senior"
        if self.salary >= 70000:  return "Mid"
        return "Junior"

    @property
    def monthly(self) -> float:
        return self.salary / 12

    def give_raise(self, pct: float) -> 'Employee':
        self.salary *= (1 + pct / 100)
        return self

    def __repr__(self):
        return f"{self.name} | {self.dept} | ${self.salary:,.0f} | {self.level}"

# Create employees from DataFrame
employees = [
    Employee(row['name'], row['dept'], row['salary'], row['years'])
    for _, row in emp.iterrows()
]

for e in sorted(employees, key=lambda x: -x.salary)[:5]:
    print(e)

# Give raises to seniors
seniors = [e for e in employees if e.level in ('Senior','Principal')]
for s in seniors:
    s.give_raise(8)
    print(f"After raise: {s}")
""",
}

# ─── LAYOUT ────────────────────────────────────────────────────────────────
left_panel, right_panel = st.columns([3, 2])

with left_panel:
    st.markdown("## 🎮 Code Playground")
    st.caption("Execute Python, Pandas, SQL — runs on your machine. `emp`, `dept`, `sales` are pre-loaded.")

    # ─── Mode selector ───────────────────────────────────────────────
    mode = st.radio("Mode:", ["🐍 Python / Pandas", "🗄️ SQL (DuckDB)"],
                    horizontal=True, label_visibility="collapsed")

    # ─── Snippet loader ───────────────────────────────────────────────
    if "current_code" not in st.session_state:
        st.session_state.current_code = SNIPPETS["📊 Pandas — Explore emp"].strip()

    snippet_names = list(SNIPPETS.keys())
    selected_snippet = st.selectbox("📌 Load snippet:", ["— custom code —"] + snippet_names,
                                    label_visibility="collapsed")
    if selected_snippet != "— custom code —":
        st.session_state.current_code = SNIPPETS[selected_snippet].strip()

    # ─── Editor ───────────────────────────────────────────────────────
    if mode == "🐍 Python / Pandas":
        code = st.text_area("", value=st.session_state.current_code,
                             height=380, key="main_editor",
                             placeholder="# Write Python/Pandas code here\n# emp, dept, sales are pre-loaded\nprint(emp.head())")
    else:
        code = st.text_area("",
            value="SELECT dept, COUNT(*) AS headcount,\n       ROUND(AVG(salary),0) AS avg_salary\nFROM emp\nGROUP BY dept\nORDER BY avg_salary DESC",
            height=380, key="sql_editor",
            placeholder="-- Write SQL\n-- Tables: emp, dept, sales\nSELECT * FROM emp")

    col_run, col_clear, col_copy = st.columns([1,1,3])
    with col_run:
        run_btn = st.button("▶ Run", type="primary", use_container_width=True)
    with col_clear:
        if st.button("🗑 Clear", use_container_width=True):
            st.session_state.current_code = ""
            st.rerun()

    # ─── Execute ──────────────────────────────────────────────────────
    if run_btn:
        with st.spinner("Running..."):
            if mode == "🐍 Python / Pandas":
                ok, stdout, dfs, err = run_code(code)
            else:
                ok_sql, df_sql, err_sql = sql_run(code)
                ok = ok_sql
                stdout = f"✅ {len(df_sql)} rows returned\n" if ok_sql else ""
                dfs = {"result": df_sql} if ok_sql and df_sql is not None else {}
                err = err_sql

        # ─── Output ───────────────────────────────────────────────────
        st.markdown("### Output")
        if ok:
            if stdout and stdout.strip():
                st.markdown(f'<div class="out-box">{stdout.replace("<","&lt;")}</div>',
                            unsafe_allow_html=True)
            for name, df in dfs.items():
                if df is not None and not name.startswith("_"):
                    label = name if not name.startswith("_") else "DataFrame"
                    st.caption(f"📊 `{label}` — {df.shape[0]} rows × {df.shape[1]} cols")
                    st.dataframe(df, use_container_width=True, height=220)
                    # Download
                    csv = df.to_csv(index=False)
                    st.download_button(f"⬇ Export {label}.csv", csv,
                                       f"{label}.csv", "text/csv",
                                       key=f"dl_{name}")
            if not stdout and not dfs:
                st.success("✅ Ran successfully (no output). Add `print()` to see results.")
        else:
            # ─── Error display with suggestions ───────────────────────
            st.markdown(f'<div class="err-box">❌ Error:<br><br>{err}</div>',
                        unsafe_allow_html=True)
            suggestions = get_suggestions(str(err))
            if suggestions:
                sug_html = "".join(f"<div style='margin:4px 0'>💡 {s}</div>" for s in suggestions)
                st.markdown(f'<div class="sug-box"><b>💡 Suggestions to fix:</b><br>{sug_html}</div>',
                            unsafe_allow_html=True)

        # ─── History ──────────────────────────────────────────────────
        if "history" not in st.session_state:
            st.session_state.history = []
        entry = {"code": code[:120] + ("..." if len(code) > 120 else ""),
                 "status": "✅" if ok else "❌"}
        if not st.session_state.history or st.session_state.history[0]["code"] != entry["code"]:
            st.session_state.history.insert(0, entry)
            st.session_state.history = st.session_state.history[:10]


# ─── Right panel ────────────────────────────────────────────────────────────
with right_panel:
    tabs = st.tabs(["📂 Data", "⌨️ Shortcuts", "🔗 Error Guide", "📜 History"])

    with tabs[0]:
        st.markdown("### Pre-loaded Data")
        ds = st.selectbox("Table:", ["emp", "dept", "sales"], key="preview_sel")
        tbl = {"emp": emp, "dept": dept, "sales": sales}[ds]
        st.dataframe(tbl, use_container_width=True, height=220)
        st.caption(f"{tbl.shape[0]} rows × {tbl.shape[1]} cols")
        # Schema
        with st.expander("Schema"):
            for col, dtype in zip(tbl.columns, tbl.dtypes):
                st.text(f"  {col:<15} {str(dtype)}")

    with tabs[1]:
        st.markdown("""
### Python / Pandas
| Pattern | Code |
|---------|------|
| Filter rows | `df[df['col'] > val]` |
| Select cols | `df[['c1','c2']]` |
| GroupBy avg | `df.groupby('dept')['salary'].mean()` |
| Sort | `df.sort_values('col', ascending=False)` |
| Join | `pd.merge(df1, df2, on='key')` |
| Add column | `df['new'] = df['a'] + df['b']` |
| Apply fn | `df['col'].apply(lambda x: x*2)` |
| Value counts | `df['col'].value_counts()` |
| Pivot | `df.pivot_table(index='a', columns='b', values='c')` |
| Corr | `df.corr()` |

### SQL (DuckDB)
```sql
SELECT *   FROM emp            -- all
WHERE dept = 'Engineering'     -- filter
GROUP BY dept                  -- group
HAVING AVG(salary) > 70000     -- filter groups
ORDER BY salary DESC LIMIT 5   -- sort & limit
JOIN dept ON emp.dept = d.dept_name
```
### DataFrame info
```python
emp.shape          # (rows, cols)
emp.dtypes         # column types
emp.describe()     # stats
emp.head(3)        # first 3 rows
emp.columns.tolist()  # all columns
emp.isna().sum()   # null counts
```
""")

    with tabs[2]:
        st.markdown("### Common Error Solutions")
        errors = [
            ("SyntaxError", "Missing `:` after `if/for/def/class` or unclosed bracket/quote"),
            ("IndentationError", "Use 4 spaces consistently. Don't mix tabs & spaces"),
            ("NameError", "Variable not defined. Check spelling or define it first"),
            ("AttributeError", "Method doesn't exist. Check `dir(obj)` or pandas docs"),
            ("KeyError", "Column/key not found. Check `df.columns` or `dict.keys()`"),
            ("TypeError", "Wrong type passed. Use `int()`, `str()`, `float()` to convert"),
            ("ValueError", "Right type, wrong value. e.g. `int('abc')` fails"),
            ("IndexError", "Index out of range. Valid: 0 to `len(list)-1`"),
            ("ImportError", "Module not found. `pip install <module>`"),
            ("ZeroDivisionError", "Dividing by zero. Add `if divisor != 0` check"),
            ("pd.read.csv", "Wrong! Use `pd.read_csv()` (underscore, not dot)"),
            ("df.drop.duplicates", "Wrong! Use `df.drop_duplicates()` (underscore)"),
            ("df.fill.na", "Wrong! Use `df.fillna()` (no space/dot)"),
            ("df.group.by", "Wrong! Use `df.groupby()` (one word, underscore)"),
            ("df.sort.values", "Wrong! Use `df.sort_values()` (underscore)"),
        ]
        for err_type, solution in errors:
            with st.expander(f"🔴 {err_type}"):
                st.markdown(f"✅ **Fix:** {solution}")

    with tabs[3]:
        st.markdown("### Run History (last 10)")
        if "history" not in st.session_state or not st.session_state.history:
            st.caption("No runs yet. Execute some code!")
        else:
            for i, h in enumerate(st.session_state.history):
                st.markdown(f"`{h['status']}` Run #{len(st.session_state.history)-i}")
                st.code(h["code"], language="python")

# ─── Keyboard shortcut hint ────────────────────────────────────────────────
st.markdown("---")
st.caption("💡 Tip: Click **Run ▶** to execute. `emp`, `dept`, `sales` are always available. "
           "SQL uses DuckDB — full SQL92 + window functions + CTEs supported.")
