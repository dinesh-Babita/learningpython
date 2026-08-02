"""
PyLearn — Python, Pandas & SQL Learning Hub
Deploy on Streamlit Cloud: https://streamlit.io/cloud
"""

import streamlit as st
import pandas as pd
import numpy as np
import io, contextlib, traceback, re

st.set_page_config(
    page_title="PyLearn — Python & Pandas Hub",
    page_icon="🐍",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── CSS ──────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Fira+Code:wght@400;500&display=swap');

html, body, [class*="css"]  { font-family: 'Inter', sans-serif; }
.main .block-container { padding-top: 1.5rem; }

/* Hero */
.hero {
    background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 60%, #ec4899 100%);
    border-radius: 16px; padding: 28px 36px; color: white; margin-bottom: 20px;
}
.hero h1 { font-size: 1.9rem; font-weight: 800; margin: 0 0 6px; letter-spacing: -0.5px; }
.hero p  { font-size: 0.95rem; opacity: .85; margin: 0; }

/* Section header */
.sec-title {
    font-size: 1.4rem; font-weight: 800; margin-bottom: 4px; letter-spacing: -0.3px;
}
.sec-sub { font-size: 0.85rem; opacity: .6; margin-bottom: 20px; }

/* Lesson card */
.lesson-card {
    border: 1px solid rgba(99,102,241,.22);
    border-radius: 12px; padding: 18px 20px;
    background: rgba(99,102,241,.05); margin-bottom: 10px;
}
.lesson-card h4 { margin: 0 0 4px; font-size: 1rem; font-weight: 700; }
.lesson-card p  { margin: 0; font-size: 0.82rem; opacity: .65; }

/* Notes callouts */
.note  { background:rgba(99,102,241,.1); border-left:4px solid #6366f1;
         border-radius:0 8px 8px 0; padding:10px 14px; margin:10px 0; font-size:.88rem; }
.tip   { background:rgba(34,197,94,.09); border-left:4px solid #22c55e;
         border-radius:0 8px 8px 0; padding:10px 14px; margin:10px 0; font-size:.88rem; }
.warn  { background:rgba(251,191,36,.1); border-left:4px solid #fbbf24;
         border-radius:0 8px 8px 0; padding:10px 14px; margin:10px 0; font-size:.88rem; }

/* SQL/Pandas table */
.eq-table { width:100%; border-collapse:collapse; font-size:.82rem; margin:12px 0; }
.eq-table th { background:rgba(99,102,241,.18); padding:8px 14px;
               border:1px solid rgba(99,102,241,.2); color:#a5b4fc; font-weight:700; }
.eq-table td { padding:8px 14px; border:1px solid rgba(99,102,241,.1);
               font-family:'Fira Code',monospace; font-size:.8rem; }
.eq-table tr:nth-child(even) td { background:rgba(99,102,241,.04); }
.eq-sql    { color:#60a5fa; }
.eq-pandas { color:#34d399; }
.eq-desc   { color:#9ca3af; font-family:Inter,sans-serif !important; font-size:.78rem !important; }

/* Result boxes */
.res-ok  { background:rgba(34,197,94,.1); border:1px solid rgba(34,197,94,.3);
           border-radius:8px; padding:10px 14px; color:#22c55e; font-weight:600; font-size:.88rem; }
.res-err { background:rgba(239,68,68,.1); border:1px solid rgba(239,68,68,.3);
           border-radius:8px; padding:10px 14px; color:#f87171; font-size:.82rem; }
.res-wrong { background:rgba(251,191,36,.1); border:1px solid rgba(251,191,36,.3);
             border-radius:8px; padding:10px 14px; color:#fbbf24; font-size:.88rem; }
.hint-box { background:rgba(251,191,36,.07); border:1px solid rgba(251,191,36,.2);
            border-radius:8px; padding:10px 14px; color:#fde68a; font-size:.85rem; margin-top:8px; }

/* Progress bar */
.prog-bar { height:6px; border-radius:3px; background:rgba(255,255,255,.1); margin:4px 0 12px; }
.prog-fill { height:100%; border-radius:3px; background:linear-gradient(90deg,#6366f1,#8b5cf6); }

/* Diff badge */
.badge-easy  { background:rgba(34,197,94,.15); color:#22c55e;
               border:1px solid rgba(34,197,94,.3); border-radius:100px;
               padding:2px 10px; font-size:.7rem; font-weight:700; }
.badge-med   { background:rgba(251,191,36,.12); color:#f59e0b;
               border:1px solid rgba(251,191,36,.3); border-radius:100px;
               padding:2px 10px; font-size:.7rem; font-weight:700; }
.badge-hard  { background:rgba(239,68,68,.1); color:#f87171;
               border:1px solid rgba(239,68,68,.25); border-radius:100px;
               padding:2px 10px; font-size:.7rem; font-weight:700; }

/* Code editor text area override */
.stTextArea textarea {
    font-family: 'Fira Code', monospace !important;
    font-size: 13px !important; line-height: 1.65 !important;
}

#MainMenu, footer, header { visibility: hidden; }
</style>
""", unsafe_allow_html=True)


# ─── SAMPLE DATA ──────────────────────────────────────────────────────────────
@st.cache_data
def get_data():
    emp = pd.DataFrame({
        'emp_id':  [1,2,3,4,5,6,7,8,9,10],
        'name':    ['Alice','Bob','Charlie','Diana','Eve','Frank','Grace','Henry','Iris','Jack'],
        'dept':    ['Engineering','HR','Engineering','Sales','HR','Sales','Engineering','Finance','Finance','Engineering'],
        'salary':  [95000,65000,88000,72000,61000,78000,105000,82000,79000,92000],
        'years':   [5,3,7,2,4,6,10,4,3,6],
        'city':    ['NYC','LA','NYC','Chicago','LA','NYC','Chicago','NYC','LA','Chicago'],
    })
    dept = pd.DataFrame({
        'dept_name': ['Engineering','HR','Sales','Finance'],
        'budget':    [500000,150000,300000,250000],
        'head_id':   [1,2,6,8],
    })
    sales = pd.DataFrame({
        'sale_id':  range(1,11),
        'product':  ['Laptop','Phone','Tablet','Laptop','Phone','Headphones','Tablet','Laptop','Phone','Headphones'],
        'region':   ['North','South','East','West','North','South','East','West','North','South'],
        'seller':   ['Alice','Bob','Charlie','Diana','Eve','Frank','Grace','Henry','Alice','Bob'],
        'amount':   [1200,800,600,1350,750,200,580,1400,820,180],
        'qty':      [1,2,1,1,3,2,1,2,1,4],
    })
    return emp, dept, sales


EMP, DEPT, SALES = get_data()

# ─── CODE / SQL EXECUTION ENGINE ──────────────────────────────────────────────
_BLOCKED = ['os.system','subprocess','shutil.rmtree','open(','__import__']

def _safe_check(code: str):
    for b in _BLOCKED:
        if b in code:
            return False, f"🚫 `{b}` is not allowed in this playground."
    return True, ""

def run_python(code: str, extra: dict = None):
    ok, msg = _safe_check(code)
    if not ok:
        return False, "", {}, msg

    printed = []
    result_dfs = {}

    def _print(*args, sep=' ', end='\n', **kw):
        parts = []
        for a in args:
            if isinstance(a, pd.DataFrame):
                result_dfs[f'_df_{len(result_dfs)}'] = a
                parts.append(f'<DataFrame {a.shape[0]}×{a.shape[1]}>')
            elif isinstance(a, pd.Series):
                parts.append(a.to_string())
            else:
                parts.append(str(a))
        printed.append(sep.join(parts) + end)

    globs = {
        'pd': pd, 'np': np, 'print': _print,
        'emp': EMP.copy(), 'dept': DEPT.copy(), 'sales': SALES.copy(),
    }
    if extra:
        globs.update(extra)

    try:
        exec(compile(code, '<user>', 'exec'), globs)
        # collect user-created DataFrames
        for k, v in globs.items():
            if isinstance(v, pd.DataFrame) and k not in ('pd','np','emp','dept','sales','__builtins__') and not k.startswith('_'):
                result_dfs[k] = v
        return True, ''.join(printed), result_dfs, None
    except Exception:
        return False, ''.join(printed), {}, traceback.format_exc(limit=5)

def run_sql(query: str):
    try:
        import duckdb
        con = duckdb.connect(':memory:')
        con.register('emp', EMP)
        con.register('dept', DEPT)
        con.register('sales', SALES)
        result = con.execute(query).df()
        return True, result, None
    except ImportError:
        # Fallback: pandasql
        try:
            import pandasql as ps
            local = {'emp': EMP, 'dept': DEPT, 'sales': SALES}
            result = ps.sqldf(query, local)
            return True, result, None
        except Exception as e2:
            return False, None, str(e2)
    except Exception as e:
        return False, None, str(e)


# ─── LESSON CONTENT ───────────────────────────────────────────────────────────
PYTHON_LESSONS = [
    {
        "id": "py1", "title": "Variables & Data Types", "diff": "Easy",
        "icon": "🔢",
        "notes": """
## Variables & Data Types in Python

Python has **no type declaration** — just assign and go.

| Type | Example | Notes |
|------|---------|-------|
| `int` | `age = 30` | Whole numbers |
| `float` | `salary = 95000.50` | Decimal numbers |
| `str` | `name = "Alice"` | Text |
| `bool` | `is_active = True` | True/False |
| `list` | `skills = ["Python","SQL"]` | Ordered, mutable |
| `dict` | `emp = {"name":"Alice"}` | Key-value pairs |

```python
name   = "Alice"
salary = 95000
years  = 5
active = True

# f-string formatting
print(f"{name} earns ${salary:,} and has {years} years experience")
# Output: Alice earns $95,000 and has 5 years experience
```
""",
        "example": 'name = "Alice"\nsalary = 95000\nyears = 5\n\nprint(f"Employee: {name}")\nprint(f"Salary: ${salary:,}")\nprint(f"Years: {years}")\nprint(type(salary))  # <class \'int\'>',
        "challenge": {
            "desc": "Create a dictionary called `employee` with keys: `name`, `dept`, `salary`, `years`. Print each value using f-strings.",
            "starter": '# Create employee dictionary\nemployee = {\n    # fill in the values\n}\n\n# Print using f-strings\nprint(f"Name   : {employee[\"name\"]}")\nprint(f"Dept   : {employee[\"dept\"]}")\nprint(f"Salary : ${employee[\"salary\"]:,}")\nprint(f"Years  : {employee[\"years\"]}")',
            "hints": [
                "💡 A dict looks like: `my_dict = {'key1': value1, 'key2': value2}`",
                "💡 Use any values you like — e.g. `'name': 'Your Name'`, `'salary': 75000`",
                "💡 Make sure `salary` is an int/float so the `:,` format works.",
            ],
            "solution": 'employee = {\n    "name": "Alice",\n    "dept": "Engineering",\n    "salary": 95000,\n    "years": 5\n}\n\nprint(f"Name   : {employee[\"name\"]}")\nprint(f"Dept   : {employee[\"dept\"]}")\nprint(f"Salary : ${employee[\"salary\"]:,}")\nprint(f"Years  : {employee[\"years\"]}")',
            "check_fn": lambda out, dfs, err: (not err and len(out) > 10, "Print at least 4 lines"),
        },
    },
    {
        "id": "py2", "title": "Lists, Loops & Conditions", "diff": "Easy",
        "icon": "🔁",
        "notes": """
## Lists, Loops & Conditions

```python
salaries = [95000, 65000, 88000, 72000, 61000, 78000]

# for loop
for s in salaries:
    print(s)

# Loop with condition
high_earners = []
for s in salaries:
    if s > 75000:
        high_earners.append(s)
print(high_earners)  # [95000, 88000, 78000]

# List comprehension (concise!)
high_earners = [s for s in salaries if s > 75000]

# enumerate — get index + value
for i, s in enumerate(salaries, 1):
    print(f"Person {i}: ${s:,}")
```
""",
        "example": 'salaries = [95000, 65000, 88000, 72000, 61000, 78000, 105000]\n\n# Find above-average salaries\navg = sum(salaries) / len(salaries)\nprint(f"Average: ${avg:,.0f}")\n\nabove_avg = [s for s in salaries if s > avg]\nprint(f"Above average: {above_avg}")\nprint(f"Count: {len(above_avg)}")',
        "challenge": {
            "desc": "Given the list `salaries`, write a loop (or comprehension) to build a list `categories` where each salary is labelled `'High'` if ≥ 85000, `'Mid'` if ≥ 65000, else `'Low'`. Print the categories.",
            "starter": 'salaries = [95000, 65000, 88000, 72000, 61000, 78000, 105000, 82000]\n\ncategories = []\nfor s in salaries:\n    # Add your condition here\n    pass\n\nprint(categories)',
            "hints": [
                "💡 Use `if/elif/else` inside the loop.",
                "💡 `categories.append('High')` etc.",
                "💡 Or as a comprehension: `['High' if s>=85000 else 'Mid' if s>=65000 else 'Low' for s in salaries]`",
            ],
            "solution": "salaries = [95000, 65000, 88000, 72000, 61000, 78000, 105000, 82000]\n\ncategories = ['High' if s >= 85000 else 'Mid' if s >= 65000 else 'Low' for s in salaries]\nprint(categories)",
            "check_fn": lambda out, dfs, err: (not err and 'High' in out and 'Low' in out, "Must print a list containing 'High' and 'Low'"),
        },
    },
    {
        "id": "py3", "title": "Functions", "diff": "Medium",
        "icon": "⚙️",
        "notes": """
## Functions in Python

```python
# Basic function
def greet(name, title="Mr."):
    return f"Hello, {title} {name}!"

print(greet("Alice", "Dr."))   # Hello, Dr. Alice!
print(greet("Bob"))             # Hello, Mr. Bob!

# Function with *args (variable args)
def total(*numbers):
    return sum(numbers)

print(total(10, 20, 30))  # 60

# Function with **kwargs
def create_employee(**kwargs):
    return kwargs

emp = create_employee(name="Alice", dept="Eng", salary=95000)
print(emp)
```
""",
        "example": 'def salary_band(salary):\n    """Categorise salary into band."""\n    if salary >= 90000:\n        return "Senior"\n    elif salary >= 70000:\n        return "Mid"\n    else:\n        return "Junior"\n\nfor s in [105000, 82000, 65000, 55000]:\n    band = salary_band(s)\n    print(f"${s:,} → {band}")',
        "challenge": {
            "desc": "Write a function `summary(name, salary, years)` that prints a formatted employee summary showing name, yearly salary, monthly salary (salary/12), and experience label ('Senior' if years≥7, 'Mid' if ≥4, else 'Junior').",
            "starter": 'def summary(name, salary, years):\n    # Calculate monthly salary\n    monthly = ...\n    # Determine experience level\n    level = ...\n    print(f"--- {name} ---")\n    print(f"Annual : ${salary:,}")\n    print(f"Monthly: ${monthly:,.0f}")\n    print(f"Level  : {level}")\n\n# Test it\nsummary("Alice", 95000, 7)\nsummary("Bob", 65000, 3)',
            "hints": [
                "💡 `monthly = salary / 12`",
                "💡 Use `if/elif/else` for the level: `'Senior' if years >= 7 else 'Mid' if years >= 4 else 'Junior'`",
                "💡 Make sure you call `summary(...)` at least once.",
            ],
            "solution": 'def summary(name, salary, years):\n    monthly = salary / 12\n    level = "Senior" if years >= 7 else "Mid" if years >= 4 else "Junior"\n    print(f"--- {name} ---")\n    print(f"Annual : ${salary:,}")\n    print(f"Monthly: ${monthly:,.0f}")\n    print(f"Level  : {level}")\n\nsummary("Alice", 95000, 7)\nsummary("Bob", 65000, 3)',
            "check_fn": lambda out, dfs, err: (not err and 'Senior' in out and 'Junior' in out, "Must print both Senior and Junior levels"),
        },
    },
]

PANDAS_LESSONS = [
    {
        "id": "pd1", "title": "DataFrames — Create & Explore", "diff": "Easy",
        "icon": "📊",
        "notes": """
## What is a DataFrame?

A **DataFrame** is a 2-D table (like an Excel sheet) with labelled rows and columns.

```python
import pandas as pd

# Create from dict
df = pd.DataFrame({
    'name':   ['Alice', 'Bob', 'Charlie'],
    'dept':   ['Eng',   'HR',  'Eng'],
    'salary': [95000,   65000, 88000]
})

# Explore
df.shape       # (3, 3)  → rows, columns
df.columns     # Index(['name', 'dept', 'salary'])
df.dtypes      # column types
df.head(2)     # first 2 rows
df.tail(2)     # last 2 rows
df.describe()  # stats for numeric columns
df.info()      # overview
```

> The `emp` DataFrame is pre-loaded. Just use `emp` in your code.
""",
        "example": 'print("Shape:", emp.shape)\nprint("\\nFirst 3 rows:")\nprint(emp.head(3))\nprint("\\nData types:")\nprint(emp.dtypes)\nprint("\\nStats:")\nprint(emp.describe())',
        "challenge": {
            "desc": "Using the pre-loaded `emp` DataFrame:\n1. Print the number of rows and columns.\n2. Print the unique departments.\n3. Print descriptive statistics for the salary column.",
            "starter": '# 1. Print shape\nprint("Rows, Cols:", ...)\n\n# 2. Unique departments\nprint("Departments:", ...)\n\n# 3. Salary stats\nprint("\\nSalary stats:")\nprint(...)',
            "hints": [
                "💡 `emp.shape` returns `(rows, cols)`",
                "💡 `emp['dept'].unique()` gives unique department names",
                "💡 `emp['salary'].describe()` gives salary statistics",
            ],
            "solution": 'print("Rows, Cols:", emp.shape)\nprint("Departments:", emp["dept"].unique())\nprint("\\nSalary stats:")\nprint(emp["salary"].describe())',
            "check_fn": lambda out, dfs, err: (not err and 'Engineering' in out, "Must print unique departments (should include Engineering)"),
        },
    },
    {
        "id": "pd2", "title": "Filtering & Selecting Data", "diff": "Easy",
        "icon": "🔍",
        "notes": """
## Filtering Data (pandas `WHERE`)

```python
# Select one column → Series
emp['salary']

# Select multiple columns → DataFrame
emp[['name', 'salary']]

# Filter rows (boolean condition)
emp[emp['dept'] == 'Engineering']

# Multiple conditions  — use & (AND) or | (OR)
eng_senior = emp[(emp['dept'] == 'Engineering') & (emp['years'] >= 5)]

# .query() — SQL-style string filter
emp.query("dept == 'Engineering' and salary > 80000")

# .isin() — match a list of values
emp[emp['dept'].isin(['Engineering', 'Finance'])]

# String contains
emp[emp['city'].str.contains('NY')]
```
""",
        "example": '# All Engineering employees\neng = emp[emp["dept"] == "Engineering"]\nprint("Engineering team:")\nprint(eng[["name","salary","years"]])\n\n# High earners outside Engineering\nhigh = emp[(emp["salary"] > 80000) & (emp["dept"] != "Engineering")]\nprint("\\nHigh earners outside Eng:")\nprint(high[["name","dept","salary"]])',
        "challenge": {
            "desc": "Filter the `emp` table to get employees who:\n- Are in **Sales OR HR** department\n- Have **more than 3 years** of experience\n\nPrint their `name`, `dept`, `salary`, and `years`.",
            "starter": '# Filter: (Sales or HR) AND years > 3\nresult = emp[...]\nprint(result[["name","dept","salary","years"]])',
            "hints": [
                "💡 Use `.isin(['Sales', 'HR'])` for the department filter.",
                "💡 Use `&` to combine: `emp[(condition1) & (condition2)]`",
                "💡 `emp[(emp['dept'].isin(['Sales','HR'])) & (emp['years'] > 3)]`",
            ],
            "solution": 'result = emp[(emp["dept"].isin(["Sales","HR"])) & (emp["years"] > 3)]\nprint(result[["name","dept","salary","years"]])',
            "check_fn": lambda out, dfs, err: (not err and 'Sales' in out or 'HR' in out, "Must print rows from Sales or HR"),
        },
    },
    {
        "id": "pd3", "title": "GroupBy & Aggregation", "diff": "Medium",
        "icon": "🗂️",
        "notes": """
## GroupBy — Summarise Data

The pandas equivalent of SQL `GROUP BY`.

```python
# GROUP BY dept, calculate mean salary
emp.groupby('dept')['salary'].mean()

# Multiple aggregations
emp.groupby('dept').agg(
    headcount = ('name', 'count'),
    avg_salary = ('salary', 'mean'),
    max_salary = ('salary', 'max'),
    avg_years  = ('years',  'mean')
).round(0)

# Group by multiple columns
emp.groupby(['dept','city'])['salary'].mean()

# Reset index to get a flat DataFrame
result = emp.groupby('dept')['salary'].mean().reset_index()
result.columns = ['dept', 'avg_salary']
```
""",
        "example": '# Department summary\nsummary = emp.groupby("dept").agg(\n    headcount  = ("name",   "count"),\n    avg_salary = ("salary", "mean"),\n    max_salary = ("salary", "max"),\n    total_yrs  = ("years",  "sum")\n).round(0).reset_index()\n\nprint(summary.to_string(index=False))',
        "challenge": {
            "desc": "Using `emp`:\n1. Find the **average salary per city** (sorted descending).\n2. Find how many employees are in **each department**.\n\nPrint both results.",
            "starter": '# 1. Average salary per city (sorted descending)\nby_city = emp.groupby("city")[...]\nprint("Avg salary by city:")\nprint(by_city)\n\n# 2. Employee count per department\nby_dept = emp.groupby("dept")...\nprint("\\nCount by dept:")\nprint(by_dept)',
            "hints": [
                "💡 `emp.groupby('city')['salary'].mean().sort_values(ascending=False)`",
                "💡 For count: `emp.groupby('dept')['name'].count()` or `emp['dept'].value_counts()`",
                "💡 `.reset_index()` converts the result back to a flat DataFrame if needed.",
            ],
            "solution": 'by_city = emp.groupby("city")["salary"].mean().sort_values(ascending=False).round(0)\nprint("Avg salary by city:")\nprint(by_city)\n\nby_dept = emp["dept"].value_counts()\nprint("\\nCount by dept:")\nprint(by_dept)',
            "check_fn": lambda out, dfs, err: (not err and 'NYC' in out, "Must include city-level aggregation"),
        },
    },
    {
        "id": "pd4", "title": "Sort, Rank & Top-N", "diff": "Easy",
        "icon": "📈",
        "notes": """
## Sorting Data (pandas `ORDER BY`)

```python
# Sort by salary descending
emp.sort_values('salary', ascending=False)

# Sort by multiple columns
emp.sort_values(['dept', 'salary'], ascending=[True, False])

# Top-N (nlargest / nsmallest)
emp.nlargest(3, 'salary')   # top 3 earners
emp.nsmallest(3, 'years')   # least experienced

# Rank within group
emp['salary_rank'] = emp.groupby('dept')['salary'].rank(ascending=False)
```
""",
        "example": 'print("=== Top 5 Earners ===")\nprint(emp.nlargest(5,"salary")[["name","dept","salary"]])\n\nprint("\\n=== Bottom 3 by Years ===")\nprint(emp.nsmallest(3,"years")[["name","dept","years","salary"]])',
        "challenge": {
            "desc": "1. Get the **top 3 highest-paid** employees per department.\n2. Create a column `salary_rank` that ranks employees within each department by salary (1 = highest).\n\nPrint the results.",
            "starter": '# Top 3 earners overall\ntop3 = emp.nlargest(3, "salary")\nprint("Top 3 earners:")\nprint(top3[["name","dept","salary"]])\n\n# Rank within department\nemp2 = emp.copy()\nemp2["salary_rank"] = emp2.groupby("dept")["salary"].rank(...)\nprint("\\nWith rank:")\nprint(emp2[["name","dept","salary","salary_rank"]].sort_values(["dept","salary_rank"]))',
            "hints": [
                "💡 `rank(ascending=False)` makes rank 1 = highest salary.",
                "💡 `emp.groupby('dept')['salary'].rank(ascending=False, method='min')`",
                "💡 Assign the result back: `emp2['salary_rank'] = ...`",
            ],
            "solution": 'top3 = emp.nlargest(3, "salary")\nprint("Top 3 earners:")\nprint(top3[["name","dept","salary"]])\n\nemp2 = emp.copy()\nemp2["salary_rank"] = emp2.groupby("dept")["salary"].rank(ascending=False, method="min")\nprint("\\nWith rank:")\nprint(emp2[["name","dept","salary","salary_rank"]].sort_values(["dept","salary_rank"]))',
            "check_fn": lambda out, dfs, err: (not err and 'Grace' in out, "Top earner is Grace (salary 105000)"),
        },
    },
    {
        "id": "pd5", "title": "Merge & Join", "diff": "Medium",
        "icon": "🔗",
        "notes": """
## Merge / Join (pandas `JOIN`)

```python
# INNER JOIN — only matching rows
pd.merge(emp, dept, left_on='dept', right_on='dept_name')

# LEFT JOIN — all emp rows, matched dept info
pd.merge(emp, dept, left_on='dept', right_on='dept_name', how='left')

# Shorthand when key name is the same
pd.merge(df1, df2, on='key')

# Concatenate (stack rows)
all_data = pd.concat([df1, df2], ignore_index=True)

# The tables available:
# emp   — employee data
# dept  — department budgets
# sales — product sales
```
""",
        "example": '# Join emp with dept to see budget info\nmerged = pd.merge(emp, dept, left_on="dept", right_on="dept_name")\nprint(merged[["name","dept","salary","budget"]].head(6))',
        "challenge": {
            "desc": "Merge `emp` and `dept` tables so you can see each employee's department budget. Then show the **top 3 employees** (by salary) along with their department's budget.\n\nPrint `name`, `dept`, `salary`, `budget`.",
            "starter": '# Merge emp with dept\nmerged = pd.merge(emp, dept, left_on="dept", right_on=...)\n\n# Top 3 by salary with budget info\ntop3 = merged.nlargest(3, "salary")\nprint(top3[["name","dept","salary","budget"]])',
            "hints": [
                "💡 `right_on='dept_name'` matches the column name in `dept` table.",
                "💡 `pd.merge(emp, dept, left_on='dept', right_on='dept_name')`",
                "💡 Then `.nlargest(3, 'salary')` to get top 3.",
            ],
            "solution": 'merged = pd.merge(emp, dept, left_on="dept", right_on="dept_name")\ntop3 = merged.nlargest(3, "salary")\nprint(top3[["name","dept","salary","budget"]])',
            "check_fn": lambda out, dfs, err: (not err and '500000' in out.replace(',','').replace('.0',''), "Budget column should show 500000 for Engineering"),
        },
    },
]

SQL_LESSONS = [
    {
        "id": "sql1", "title": "SELECT — Read Data", "diff": "Easy", "icon": "📖",
        "sql_eq": [
            ("SELECT * FROM emp",                     "emp  (or print(emp))",                 "All rows & columns"),
            ("SELECT name, salary FROM emp",          "emp[['name','salary']]",               "Select columns"),
            ("SELECT DISTINCT dept FROM emp",         "emp['dept'].unique()",                 "Unique values"),
            ("SELECT COUNT(*) FROM emp",              "len(emp)  or  emp.shape[0]",           "Row count"),
            ("SELECT TOP 5 * FROM emp",               "emp.head(5)",                          "First 5 rows"),
        ],
        "notes": """
The simplest SQL query — `SELECT` — maps directly to DataFrame indexing in pandas.

```python
# SQL:    SELECT * FROM emp
print(emp)

# SQL:    SELECT name, salary FROM emp
print(emp[['name','salary']])

# SQL:    SELECT DISTINCT dept FROM emp
print(emp['dept'].unique())

# SQL:    SELECT COUNT(*) FROM emp
print(len(emp))

# SQL:    SELECT TOP 5 * FROM emp
print(emp.head(5))
```
""",
        "challenge": {
            "desc": "Write pandas code that mimics:\n```sql\nSELECT name, dept, salary FROM emp WHERE salary > 80000\n```\nPrint only the `name`, `dept`, and `salary` columns for employees earning more than 80,000.",
            "starter": '# Pandas equivalent of:\n# SELECT name, dept, salary FROM emp WHERE salary > 80000\n\nresult = emp[emp["salary"] > 80000][...]\nprint(result)',
            "hints": [
                "💡 First filter: `emp[emp['salary'] > 80000]`",
                "💡 Then select columns: `[['name','dept','salary']]`",
                "💡 `emp[emp['salary'] > 80000][['name','dept','salary']]`",
            ],
            "solution": 'result = emp[emp["salary"] > 80000][["name","dept","salary"]]\nprint(result)',
            "check_fn": lambda out, dfs, err: (not err and 'Alice' in out and 'Grace' in out, "Must show Alice and Grace (both earn > 80000)"),
        },
    },
    {
        "id": "sql2", "title": "WHERE — Filter Rows", "diff": "Easy", "icon": "🎯",
        "sql_eq": [
            ("WHERE dept = 'Engineering'",             "emp[emp['dept'] == 'Engineering']",          "Exact match"),
            ("WHERE salary > 80000",                   "emp[emp['salary'] > 80000]",                 "Greater than"),
            ("WHERE salary BETWEEN 65000 AND 85000",  "emp[emp['salary'].between(65000, 85000)]",   "Range"),
            ("WHERE dept IN ('Eng','HR')",             "emp[emp['dept'].isin(['Engineering','HR'])]","In list"),
            ("WHERE name LIKE 'A%'",                   "emp[emp['name'].str.startswith('A')]",       "Starts with"),
            ("WHERE dept = 'Eng' AND years > 3",       "emp[(emp['dept']=='Eng') & (emp['years']>3)]","AND condition"),
            ("WHERE dept = 'Eng' OR dept = 'HR'",      "emp[(emp['dept']=='Eng') | (emp['dept']=='HR')]","OR condition"),
        ],
        "notes": """
SQL `WHERE` = pandas boolean indexing. Key rule: use `&` for AND, `|` for OR, always wrap each condition in parentheses.

```python
# String match
emp[emp['dept'] == 'Engineering']

# Numeric
emp[emp['salary'] > 80000]

# Range (BETWEEN)
emp[emp['salary'].between(65000, 85000)]

# In a list (IN)
emp[emp['dept'].isin(['Engineering', 'Finance'])]

# String pattern (LIKE)
emp[emp['city'].str.startswith('N')]   # Cities starting with N
emp[emp['name'].str.contains('li')]    # Names containing 'li'

# AND / OR
emp[(emp['dept'] == 'Engineering') & (emp['salary'] > 90000)]
```
""",
        "challenge": {
            "desc": "Write pandas code for:\n```sql\nSELECT * FROM emp\nWHERE salary BETWEEN 70000 AND 95000\n  AND city IN ('NYC', 'Chicago')\nORDER BY salary DESC\n```",
            "starter": '# Multi-condition filter + sort\nresult = emp[\n    emp["salary"].between(70000, 95000) &\n    emp["city"].isin(...)\n].sort_values(...)\n\nprint(result[["name","dept","salary","city"]])',
            "hints": [
                "💡 `emp['salary'].between(70000, 95000)` handles the range.",
                "💡 `emp['city'].isin(['NYC','Chicago'])` handles the IN clause.",
                "💡 `.sort_values('salary', ascending=False)` for ORDER BY DESC.",
            ],
            "solution": 'result = emp[\n    emp["salary"].between(70000, 95000) &\n    emp["city"].isin(["NYC","Chicago"])\n].sort_values("salary", ascending=False)\n\nprint(result[["name","dept","salary","city"]])',
            "check_fn": lambda out, dfs, err: (not err and len(out) > 20, "Should print filtered employees"),
        },
    },
    {
        "id": "sql3", "title": "GROUP BY & Aggregation", "diff": "Medium", "icon": "📊",
        "sql_eq": [
            ("SELECT dept, COUNT(*) FROM emp GROUP BY dept",                   "emp.groupby('dept').size()",                          "Count per group"),
            ("SELECT dept, AVG(salary) FROM emp GROUP BY dept",                "emp.groupby('dept')['salary'].mean()",                 "Average"),
            ("SELECT dept, SUM(salary) FROM emp GROUP BY dept",                "emp.groupby('dept')['salary'].sum()",                  "Sum"),
            ("SELECT dept, MAX(salary) FROM emp GROUP BY dept",                "emp.groupby('dept')['salary'].max()",                  "Maximum"),
            ("GROUP BY dept HAVING AVG(salary) > 80000",                       "...groupby().filter(lambda x: x['salary'].mean() > 80000)", "HAVING"),
            ("SELECT dept, AVG(sal), COUNT(*) FROM emp GROUP BY dept",         "emp.groupby('dept').agg({'salary':'mean','name':'count'})", "Multiple aggs"),
        ],
        "notes": """
SQL `GROUP BY` ↔ pandas `.groupby()`. The aggregation functions map directly.

```python
# SQL: SELECT dept, AVG(salary) FROM emp GROUP BY dept
emp.groupby('dept')['salary'].mean()

# Multiple aggregations (like SELECT multiple functions)
emp.groupby('dept').agg(
    avg_salary = ('salary', 'mean'),
    max_salary = ('salary', 'max'),
    headcount  = ('name',   'count')
).round(0)

# HAVING (filter after groupby)
# SQL: HAVING AVG(salary) > 80000
emp.groupby('dept').filter(lambda g: g['salary'].mean() > 80000)
```
""",
        "challenge": {
            "desc": "Mimic this SQL:\n```sql\nSELECT dept,\n       COUNT(*) AS headcount,\n       AVG(salary) AS avg_salary,\n       MAX(salary) AS top_salary\nFROM emp\nGROUP BY dept\nHAVING AVG(salary) > 75000\nORDER BY avg_salary DESC\n```",
            "starter": '# GroupBy with multiple aggregations + HAVING + ORDER BY\nresult = emp.groupby("dept").agg(\n    headcount  = ("name",   "count"),\n    avg_salary = ("salary", ...),\n    top_salary = ("salary", ...)\n).round(0).reset_index()\n\n# Filter departments where avg_salary > 75000\nresult = result[result["avg_salary"] > 75000]\n\n# Sort\nresult = result.sort_values("avg_salary", ascending=False)\nprint(result.to_string(index=False))',
            "hints": [
                "💡 Use `'mean'` for avg_salary and `'max'` for top_salary in the `.agg()` call.",
                "💡 `.reset_index()` flattens the grouped result into a regular DataFrame.",
                "💡 Then filter: `result[result['avg_salary'] > 75000]`",
            ],
            "solution": 'result = emp.groupby("dept").agg(\n    headcount  = ("name",   "count"),\n    avg_salary = ("salary", "mean"),\n    top_salary = ("salary", "max")\n).round(0).reset_index()\n\nresult = result[result["avg_salary"] > 75000]\nresult = result.sort_values("avg_salary", ascending=False)\nprint(result.to_string(index=False))',
            "check_fn": lambda out, dfs, err: (not err and 'Engineering' in out, "Must show Engineering (highest avg salary)"),
        },
    },
    {
        "id": "sql4", "title": "JOIN Tables", "diff": "Medium", "icon": "🔗",
        "sql_eq": [
            ("INNER JOIN",          "pd.merge(df1, df2, on='key')",              "Only matching rows"),
            ("LEFT JOIN",           "pd.merge(df1, df2, on='key', how='left')",  "All left rows"),
            ("RIGHT JOIN",          "pd.merge(df1, df2, on='key', how='right')", "All right rows"),
            ("FULL OUTER JOIN",     "pd.merge(df1, df2, on='key', how='outer')", "All rows from both"),
            ("UNION ALL",           "pd.concat([df1, df2], ignore_index=True)",  "Stack rows"),
        ],
        "notes": """
SQL JOINs ↔ `pd.merge()`.

```python
# Available tables:
# emp  (emp_id, name, dept, salary, years, city)
# dept (dept_name, budget, head_id)
# sales (sale_id, product, region, seller, amount, qty)

# INNER JOIN emp + dept
pd.merge(emp, dept, left_on='dept', right_on='dept_name')

# LEFT JOIN (keep all emp rows)
pd.merge(emp, dept, left_on='dept', right_on='dept_name', how='left')

# Stack two DataFrames (UNION ALL)
combined = pd.concat([df_2022, df_2023], ignore_index=True)
```
""",
        "challenge": {
            "desc": "Join `emp` and `dept` to show each employee with their department budget. Then show the **average salary as a % of the department budget** per department.\n\nColumns to print: `dept`, `avg_salary`, `budget`, `salary_pct_of_budget`.",
            "starter": '# Join tables\nmerged = pd.merge(emp, dept, left_on="dept", right_on="dept_name")\n\n# Group by dept\nsummary = merged.groupby("dept").agg(\n    avg_salary = ("salary","mean"),\n    budget     = ("budget","first")\n).reset_index()\n\n# Calculate %\nsummary["salary_pct"] = (summary["avg_salary"] / summary["budget"] * 100).round(2)\nprint(summary[["dept","avg_salary","budget","salary_pct"]].to_string(index=False))',
            "hints": [
                "💡 `pd.merge(emp, dept, left_on='dept', right_on='dept_name')`",
                "💡 Use `'first'` to get the budget (same for all rows in a dept): `agg(budget=('budget','first'))`",
                "💡 `(avg_salary / budget * 100).round(2)` for the percentage",
            ],
            "solution": 'merged = pd.merge(emp, dept, left_on="dept", right_on="dept_name")\nsummary = merged.groupby("dept").agg(\n    avg_salary = ("salary","mean"),\n    budget     = ("budget","first")\n).reset_index()\nsummary["salary_pct"] = (summary["avg_salary"] / summary["budget"] * 100).round(2)\nprint(summary[["dept","avg_salary","budget","salary_pct"]].to_string(index=False))',
            "check_fn": lambda out, dfs, err: (not err and 'budget' in out.lower() or '500000' in out.replace(',',''), "Must show budget column"),
        },
    },
]


# ─── UI HELPERS ───────────────────────────────────────────────────────────────
def show_code(code: str, lang="python"):
    st.code(code.strip(), language=lang)

def show_note(text: str, kind="note"):
    css = {"note":"note","tip":"tip","warn":"warn"}.get(kind,"note")
    st.markdown(f'<div class="{css}">{text}</div>', unsafe_allow_html=True)

def code_editor(label: str, default: str, key: str, height: int = 200) -> str:
    return st.text_area(label, value=default.strip(), height=height, key=key,
                        help="Write Python code here. Press Run ▶ to execute.")

def run_challenge(code: str, challenge: dict, lesson_id: str):
    """Execute challenge code and give feedback."""
    ok, stdout, dfs, err = run_python(code)
    state_key = f"hint_{lesson_id}"
    if state_key not in st.session_state:
        st.session_state[state_key] = 0

    if err:
        st.markdown(f'<div class="res-err">❌ Error:<br><pre style="font-size:.78rem;margin:6px 0 0">{err}</pre></div>', unsafe_allow_html=True)
        _show_hints(challenge, state_key)
        return

    check_fn = challenge.get("check_fn")
    passed = True
    check_msg = ""
    if check_fn:
        passed, check_msg = check_fn(stdout, dfs, err)

    if passed:
        st.markdown('<div class="res-ok">✅ Correct! Great work.</div>', unsafe_allow_html=True)
        prog_key = f"done_{lesson_id}"
        st.session_state[prog_key] = True
        st.session_state[state_key] = 0  # reset hints
    else:
        st.markdown(f'<div class="res-wrong">⚠️ Not quite. {check_msg}</div>', unsafe_allow_html=True)
        _show_hints(challenge, state_key)

    if stdout:
        st.text("Output:")
        st.code(stdout, language=None)
    for name, df in dfs.items():
        if not name.startswith('_'):
            st.dataframe(df, use_container_width=True)

def _show_hints(challenge: dict, state_key: str):
    hints = challenge.get("hints", [])
    n_shown = st.session_state.get(state_key, 0)
    if hints:
        col1, col2 = st.columns([1,4])
        with col1:
            if n_shown < len(hints) and st.button("💡 Get Hint", key=f"hbtn_{state_key}"):
                st.session_state[state_key] = n_shown + 1
                st.rerun()
        with col2:
            if n_shown > 0 and st.button("Show Solution", key=f"solbtn_{state_key}"):
                st.session_state[state_key] = 99
                st.rerun()
        for i in range(min(n_shown, len(hints))):
            st.markdown(f'<div class="hint-box">{hints[i]}</div>', unsafe_allow_html=True)
        if st.session_state.get(state_key, 0) == 99:
            st.markdown("**Solution:**")
            st.code(challenge["solution"], language="python")

def lesson_expander(lesson: dict, ns: str):
    """Render a lesson as an expander with Notes / Try It / Challenge tabs."""
    diff_css = {"Easy":"badge-easy","Medium":"badge-med","Hard":"badge-hard"}.get(lesson.get("diff","Easy"),"badge-easy")
    done = "✅ " if st.session_state.get(f"done_{lesson['id']}") else ""
    label = f"{lesson['icon']}  {done}{lesson['title']}  — {lesson.get('diff','Easy')}"

    with st.expander(label, expanded=False):
        tabs = st.tabs(["📖 Notes", "💻 Try It", "🎯 Challenge"])

        with tabs[0]:
            if "sql_eq" in lesson:
                st.markdown("### SQL ↔ Pandas Equivalence")
                rows = "".join(
                    f"<tr><td class='eq-sql'>{s}</td><td class='eq-pandas'>{p}</td><td class='eq-desc'>{d}</td></tr>"
                    for s, p, d in lesson["sql_eq"]
                )
                st.markdown(f"""<table class='eq-table'>
                    <tr><th>SQL</th><th>Pandas</th><th>Description</th></tr>{rows}
                </table>""", unsafe_allow_html=True)
                st.markdown("---")
            st.markdown(lesson["notes"])

        with tabs[1]:
            user_code_try = code_editor("Try the example:", lesson["example"], f"try_{ns}_{lesson['id']}", height=180)
            if st.button("▶ Run", key=f"run_try_{ns}_{lesson['id']}"):
                ok, stdout, dfs, err = run_python(user_code_try)
                if err:
                    st.error(err)
                else:
                    if stdout:
                        st.code(stdout, language=None)
                    for name, df in dfs.items():
                        if not name.startswith('_'):
                            st.dataframe(df, use_container_width=True)
                    if not stdout and not dfs:
                        st.info("Code ran with no output. Add `print()` to see results.")

        with tabs[2]:
            challenge = lesson.get("challenge", {})
            st.markdown(f"**Task:**  {challenge.get('desc','')}")
            show_note("Tables available: `emp`, `dept`, `sales` — use them directly in your code.", "tip")
            user_code_ch = code_editor("Write your solution:", challenge.get("starter",""), f"ch_{ns}_{lesson['id']}", height=220)
            if st.button("▶ Submit", key=f"sub_{ns}_{lesson['id']}"):
                run_challenge(user_code_ch, challenge, lesson["id"])


# ─── PAGES ────────────────────────────────────────────────────────────────────
def page_home():
    st.markdown("""<div class="hero">
        <h1>🐍 PyLearn — Python & Pandas Learning Hub</h1>
        <p>Master Python, Pandas, and SQL with hands-on notes, live code, and guided challenges.</p>
    </div>""", unsafe_allow_html=True)

    # Stats row
    total_done = sum(1 for k in st.session_state if k.startswith("done_") and st.session_state[k])
    total_challenges = len(PYTHON_LESSONS) + len(PANDAS_LESSONS) + len(SQL_LESSONS)
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Python Lessons", len(PYTHON_LESSONS))
    c2.metric("Pandas Lessons", len(PANDAS_LESSONS))
    c3.metric("SQL + Pandas", len(SQL_LESSONS))
    c4.metric("Challenges Done", f"{total_done}/{total_challenges}")

    st.markdown("---")
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 📚 Learning Path")
        for step, (icon, title, key) in enumerate([
            ("🔢","Python Basics","Python Basics"),
            ("📊","Pandas DataFrames","Pandas"),
            ("🗄️","SQL with Pandas","SQL + Pandas"),
        ], 1):
            done = sum(1 for l in {"Python Basics":PYTHON_LESSONS,"Pandas":PANDAS_LESSONS,"SQL + Pandas":SQL_LESSONS}[key]
                       if st.session_state.get(f"done_{l['id']}"))
            total = len({"Python Basics":PYTHON_LESSONS,"Pandas":PANDAS_LESSONS,"SQL + Pandas":SQL_LESSONS}[key])
            pct = int(done / total * 100) if total else 0
            st.markdown(f"**{step}. {icon} {title}** — {done}/{total} done")
            st.markdown(f'<div class="prog-bar"><div class="prog-fill" style="width:{pct}%"></div></div>', unsafe_allow_html=True)

    with col2:
        st.markdown("### 🗄️ Sample Data Available")
        st.markdown("These tables are pre-loaded and ready to use in any code block:")
        tab = st.selectbox("Preview table", ["emp", "dept", "sales"])
        df_map = {"emp": EMP, "dept": DEPT, "sales": SALES}
        st.dataframe(df_map[tab], use_container_width=True)

    st.markdown("---")
    st.markdown("### 💡 SQL ↔ Pandas Quick Reference")
    data = [
        ("SELECT * FROM emp",             "print(emp)  or  emp"),
        ("SELECT col1, col2 FROM emp",    "emp[['col1','col2']]"),
        ("WHERE dept = 'Engineering'",    "emp[emp['dept']=='Engineering']"),
        ("WHERE salary > 80000",          "emp[emp['salary']>80000]"),
        ("GROUP BY dept",                 "emp.groupby('dept')"),
        ("AVG(salary)",                   ".mean()  /  .agg({'salary':'mean'})"),
        ("ORDER BY salary DESC",          ".sort_values('salary',ascending=False)"),
        ("LIMIT 5",                       "emp.head(5)"),
        ("INNER JOIN dept ON dept=dept_name", "pd.merge(emp, dept, left_on='dept', right_on='dept_name')"),
        ("COUNT(*)",                      "len(emp)  or  emp.shape[0]"),
    ]
    rows = "".join(f"<tr><td class='eq-sql'>{s}</td><td class='eq-pandas'>{p}</td></tr>" for s,p in data)
    st.markdown(f"""<table class='eq-table'>
        <tr><th>SQL</th><th>Pandas Equivalent</th></tr>{rows}
    </table>""", unsafe_allow_html=True)


def page_python():
    st.markdown('<div class="sec-title">🔢 Python Basics</div>', unsafe_allow_html=True)
    st.markdown('<div class="sec-sub">Core Python skills you need before mastering Pandas.</div>', unsafe_allow_html=True)
    for lesson in PYTHON_LESSONS:
        lesson_expander(lesson, "py")


def page_pandas():
    st.markdown('<div class="sec-title">📊 Pandas — DataFrames</div>', unsafe_allow_html=True)
    st.markdown('<div class="sec-sub">Learn to manipulate, filter, group, merge, and analyse tabular data.</div>', unsafe_allow_html=True)
    for lesson in PANDAS_LESSONS:
        lesson_expander(lesson, "pd")


def page_sql():
    st.markdown('<div class="sec-title">🗄️ SQL with Pandas</div>', unsafe_allow_html=True)
    st.markdown('<div class="sec-sub">SQL is just Pandas in disguise. Learn the equivalences and run real SQL queries.</div>', unsafe_allow_html=True)
    for lesson in SQL_LESSONS:
        lesson_expander(lesson, "sq")

    st.markdown("---")
    st.markdown("### ⚡ Live SQL Runner")
    st.markdown("Write real SQL queries against the sample data using DuckDB.")
    show_note("Tables: `emp`, `dept`, `sales` — use them directly in your SQL.", "tip")

    sql_query = st.text_area(
        "SQL Query:",
        value="SELECT dept, COUNT(*) AS headcount, ROUND(AVG(salary),0) AS avg_salary\nFROM emp\nGROUP BY dept\nORDER BY avg_salary DESC",
        height=120, key="sql_runner",
        help="Run SQL against emp, dept, sales tables using DuckDB"
    )
    col1, col2 = st.columns([1,5])
    with col1:
        run_sql_btn = st.button("▶ Run SQL", type="primary")
    if run_sql_btn:
        ok, result, err = run_sql(sql_query)
        if ok:
            st.success(f"✅ Query returned {len(result)} rows")
            st.dataframe(result, use_container_width=True)
            # Show pandas equivalent
            st.markdown("**Pandas equivalent:**")
            st.code(sql_to_pandas_hint(sql_query), language="python")
        else:
            st.error(f"SQL Error: {err}")
            if "duckdb" in (err or "").lower() or "No module" in (err or ""):
                st.info("💡 Install DuckDB: `pip install duckdb` — or add it to requirements.txt")


def page_free_code():
    st.markdown('<div class="sec-title">🧪 Free Code Playground</div>', unsafe_allow_html=True)
    st.markdown('<div class="sec-sub">Write any Python/Pandas code. emp, dept, sales tables are pre-loaded.</div>', unsafe_allow_html=True)

    show_note("Available: `emp`, `dept`, `sales` DataFrames, `pd` (pandas), `np` (numpy)", "tip")

    default = '# Free playground — all tables are pre-loaded\nprint("=== Employee Table ===")\nprint(emp.head())\n\nprint("\\n=== Dept Summary ===")\nsummary = emp.groupby("dept").agg(\n    count      = ("name", "count"),\n    avg_salary = ("salary", "mean")\n).round(0)\nprint(summary)'

    code = code_editor("Your code:", default, key="free_code", height=300)
    if st.button("▶ Run Code", type="primary"):
        ok, stdout, dfs, err = run_python(code)
        if err:
            st.error(err)
        else:
            if stdout:
                st.code(stdout, language=None)
            for name, df in dfs.items():
                if not name.startswith('_'):
                    st.markdown(f"**Variable `{name}`:**")
                    st.dataframe(df, use_container_width=True)
            if not stdout and not dfs:
                st.info("No output. Add `print()` statements to display results.")


def page_data():
    st.markdown('<div class="sec-title">📂 Sample Data</div>', unsafe_allow_html=True)

    for name, df in [("emp — Employees", EMP), ("dept — Departments", DEPT), ("sales — Sales Records", SALES)]:
        st.markdown(f"#### {name}")
        st.dataframe(df, use_container_width=True)
        c1, c2, c3 = st.columns(3)
        c1.metric("Rows", df.shape[0])
        c2.metric("Columns", df.shape[1])
        c3.metric("Null values", int(df.isna().sum().sum()))
        with st.expander("📊 describe()"):
            st.dataframe(df.describe(include='all'), use_container_width=True)
        st.markdown("---")


# ─── SQL → PANDAS HINT ────────────────────────────────────────────────────────
def sql_to_pandas_hint(sql: str) -> str:
    """Rough SQL-to-pandas translation for display only."""
    sql_clean = sql.strip().upper()
    lines = []
    if re.search(r'GROUP BY', sql_clean):
        m = re.search(r'FROM\s+(\w+)', sql_clean)
        tbl = m.group(1).lower() if m else "df"
        g = re.search(r'GROUP BY\s+([\w,\s]+)', sql_clean)
        grp = g.group(1).strip().lower() if g else "col"
        lines.append(f"{tbl}.groupby('{grp}').agg(...)  # see Pandas lesson for full syntax")
    elif re.search(r'WHERE', sql_clean):
        m = re.search(r'FROM\s+(\w+)', sql_clean)
        tbl = m.group(1).lower() if m else "df"
        lines.append(f"{tbl}[{tbl}['col'] == value]  # Replace with actual condition")
    elif re.search(r'JOIN', sql_clean):
        lines.append("pd.merge(df1, df2, on='key')  # See JOIN lesson for details")
    elif re.search(r'ORDER BY', sql_clean):
        m = re.search(r'ORDER BY\s+(\w+)\s*(ASC|DESC)?', sql_clean)
        col = m.group(1).lower() if m else "col"
        asc = "False" if m and "DESC" in (m.group(2) or "") else "True"
        lines.append(f"df.sort_values('{col}', ascending={asc})")
    else:
        lines.append("# Direct equivalent:\nprint(df)  # SELECT * FROM table")
    return "\n".join(lines)


# ─── MAIN ─────────────────────────────────────────────────────────────────────
def main():
    # Sidebar
    with st.sidebar:
        st.markdown("## 🐍 PyLearn")
        st.markdown("*Python & Pandas Hub*")
        st.markdown("---")
        page = st.radio(
            "Navigate",
            ["🏠 Home", "🔢 Python Basics", "📊 Pandas", "🗄️ SQL + Pandas", "🧪 Free Playground", "📂 Sample Data"],
            label_visibility="collapsed"
        )
        st.markdown("---")

        # Progress
        total_done = sum(1 for k in st.session_state if k.startswith("done_") and st.session_state[k])
        total = len(PYTHON_LESSONS) + len(PANDAS_LESSONS) + len(SQL_LESSONS)
        pct = int(total_done / total * 100) if total else 0
        st.markdown(f"**Progress: {total_done}/{total}** ({pct}%)")
        st.markdown(f'<div class="prog-bar"><div class="prog-fill" style="width:{pct}%"></div></div>', unsafe_allow_html=True)

        st.markdown("---")
        st.markdown("**Quick Tip 💡**")
        tips = [
            "`emp.head()` — first 5 rows",
            "`emp.shape` — (rows, cols)",
            "`emp['dept'].unique()` — unique values",
            "`emp.describe()` — stats",
            "`emp.groupby('dept')['salary'].mean()`",
            "`pd.merge(a, b, on='key')`",
        ]
        import random
        tip_key = "daily_tip"
        if tip_key not in st.session_state:
            st.session_state[tip_key] = random.choice(tips)
        st.code(st.session_state[tip_key], language="python")

    # Route
    if "Home" in page:
        page_home()
    elif "Python" in page:
        page_python()
    elif "Pandas" in page:
        page_pandas()
    elif "SQL" in page:
        page_sql()
    elif "Playground" in page:
        page_free_code()
    elif "Data" in page:
        page_data()


if __name__ == "__main__":
    main()
