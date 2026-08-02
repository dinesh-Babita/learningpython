"""Pandas complete API notes — every method, accessor, and function."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from utils import apply_css, section, callout, inline_run

import streamlit as st

st.set_page_config(page_title="Pandas Notes — PyDE", page_icon="🐼", layout="wide")
apply_css()

st.markdown('<div class="hero"><h1>🐼 Pandas — Complete API Reference</h1>'
            '<p>pd.* · df.* · Series · loc/iloc · groupby · merge · str · dt · pivot · rolling — every method</p></div>',
            unsafe_allow_html=True)

TOPICS = [
    "Creating DataFrames", "Viewing & Info", "Selection — [] loc iloc",
    "Filtering & Query", "Adding & Modifying Columns", "Sorting & Ranking",
    "GroupBy & Aggregation", "Merge, Join & Concat", "Missing Data",
    "String Operations (str)", "DateTime (dt)", "Reshaping & Pivot",
    "Window Functions", "Apply & Transform", "Input / Output (I/O)",
    "Categorical & Dtype Ops", "pd.* Utility Functions"
]

with st.sidebar:
    st.markdown("### 🐼 Pandas Topics")
    topic = st.radio("", TOPICS, label_visibility="collapsed")
st.markdown(f"## {topic}")

# ══════════════════════════════════════════════════════════════════════════════
if topic == "Creating DataFrames":
    callout("All creation examples below use <code>emp</code>, <code>dept</code>, <code>sales</code> (pre-loaded). "
            "You can also create your own.", "note")
    inline_run("""
import pandas as pd, numpy as np

# ── From dict of lists ────────────────────────────────────────────
df1 = pd.DataFrame({
    'name':   ['Alice', 'Bob', 'Charlie'],
    'dept':   ['Eng',   'HR',  'Eng'],
    'salary': [95000,   65000, 88000],
})
print("From dict:"); print(df1)

# ── From list of dicts ────────────────────────────────────────────
rows = [{'name':'Diana','salary':72000}, {'name':'Eve','salary':61000}]
df2 = pd.DataFrame(rows)
print("\\nFrom list of dicts:"); print(df2)

# ── From CSV string ───────────────────────────────────────────────
import io
csv_str = "name,dept,salary\\nAlice,Eng,95000\\nBob,HR,65000"
df3 = pd.read_csv(io.StringIO(csv_str))
print("\\nFrom CSV string:"); print(df3)

# ── Predefined ranges ─────────────────────────────────────────────
df_range = pd.DataFrame({'x': range(5), 'sq': [i**2 for i in range(5)]})
print("\\nRange DataFrame:"); print(df_range)

# ── From numpy ────────────────────────────────────────────────────
arr = np.random.randint(50000, 120000, size=(4,3))
df_np = pd.DataFrame(arr, columns=['base','bonus','total'])
print("\\nFrom numpy:"); print(df_np)

# ── pd.date_range ─────────────────────────────────────────────────
dates = pd.date_range(start='2024-01', periods=4, freq='QE')
print("\\nQuarterly dates:"); print(dates)

# ── pd.Series ─────────────────────────────────────────────────────
s = pd.Series([95000,65000,88000], index=['Alice','Bob','Charlie'], name='salary')
print("\\nSeries:"); print(s)
""", key="cr1", height=420)

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "Viewing & Info":
    inline_run("""
# All examples use the pre-loaded emp DataFrame
print("── head / tail ──────────────────────────────")
print(emp.head(3))
print(emp.tail(2))

print("\\n── shape, size, ndim ────────────────────────")
print(f"shape: {emp.shape}")     # (rows, cols)
print(f"size:  {emp.size}")      # total cells
print(f"ndim:  {emp.ndim}")      # always 2 for DataFrame

print("\\n── dtypes ───────────────────────────────────")
print(emp.dtypes)

print("\\n── columns & index ──────────────────────────")
print(emp.columns.tolist())
print(emp.index.tolist()[:5])

print("\\n── info ─────────────────────────────────────")
emp.info()   # prints directly (not to stdout buffer)

print("\\n── describe ─────────────────────────────────")
print(emp.describe())

print("\\n── describe all columns (include='all') ─────")
print(emp.describe(include='all'))

print("\\n── value_counts ─────────────────────────────")
print(emp['dept'].value_counts())
print(emp['city'].value_counts(normalize=True).round(2))  # %

print("\\n── nunique (unique count per column) ─────────")
print(emp.nunique())

print("\\n── memory_usage ──────────────────────────────")
print(emp.memory_usage(deep=True))
""", key="vi1", height=420)

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "Selection — [] loc iloc":
    tabs = st.tabs(["[] Basics", "loc — label based", "iloc — position based", "at / iat / xs"])
    with tabs[0]:
        inline_run("""
# ── Single column → Series ────────────────────────────────────────
print(emp['salary'])

# ── Multiple columns → DataFrame ──────────────────────────────────
print(emp[['name','dept','salary']])

# ── Row slice (by position, like Python slice) ────────────────────
print(emp[2:5])      # rows 2,3,4 (positional)

# ── Boolean mask ──────────────────────────────────────────────────
mask = emp['salary'] > 80000
print(emp[mask])

# ── Column attribute access (only works for simple names) ─────────
print(emp.salary.head(3))    # same as emp['salary']
""", key="sel1")
    with tabs[1]:
        inline_run("""
# loc — label-based (inclusive end)
# emp.loc[row_label, col_label]

# ── Single row by index ───────────────────────────────────────────
print(emp.loc[0])       # first row as Series

# ── Range of rows ─────────────────────────────────────────────────
print(emp.loc[0:3])     # rows 0,1,2,3 (inclusive!)

# ── Row + column ──────────────────────────────────────────────────
print(emp.loc[0, 'name'])          # single value
print(emp.loc[0:3, 'name':'dept']) # slice both

# ── List of rows + columns ────────────────────────────────────────
print(emp.loc[[0,2,4], ['name','salary']])

# ── Boolean condition with loc ────────────────────────────────────
print(emp.loc[emp['dept']=='Engineering', ['name','salary','years']])

# ── Set value with loc ────────────────────────────────────────────
emp2 = emp.copy()
emp2.loc[emp2['salary'] > 100000, 'salary'] *= 1.05  # 5% raise
print(emp2[['name','salary']].head())

# ── Named index (set_index first) ─────────────────────────────────
emp_idx = emp.set_index('name')
print(emp_idx.loc['Alice'])
print(emp_idx.loc[['Alice','Bob'], 'salary'])
""", key="loc1")
    with tabs[2]:
        inline_run("""
# iloc — integer position-based (exclusive end like Python slicing)

# ── Single cell ───────────────────────────────────────────────────
print(emp.iloc[0, 0])        # row 0, col 0

# ── Row slice ─────────────────────────────────────────────────────
print(emp.iloc[0:3])         # rows 0,1,2

# ── Column slice ──────────────────────────────────────────────────
print(emp.iloc[:, 1:4])      # all rows, cols 1,2,3

# ── Specific rows & cols ──────────────────────────────────────────
print(emp.iloc[[0,2,4], [1,2,3]])

# ── Last N rows ───────────────────────────────────────────────────
print(emp.iloc[-3:])

# ── Every other row ───────────────────────────────────────────────
print(emp.iloc[::2])

# ── Set values with iloc ──────────────────────────────────────────
emp2 = emp.copy()
emp2.iloc[0, 3] = 100000   # set row 0, col 3 (salary)
print(emp2.head(2))
""", key="iloc1")
    with tabs[3]:
        inline_run("""
# ── at — label-based single value (faster than loc for scalars) ───
print(emp.at[0, 'name'])     # 'Alice'
emp2 = emp.copy()
emp2.at[0, 'salary'] = 99000

# ── iat — position-based single value (faster than iloc) ──────────
print(emp.iat[0, 2])         # row 0, col 2 → value of salary

# ── xs — cross-section (useful with MultiIndex) ───────────────────
print(emp.xs(0))             # row 0 (same as loc[0] for simple index)

# ── MultiIndex example ────────────────────────────────────────────
import pandas as pd
multi = emp.set_index(['dept','name'])
print(multi.xs('Engineering'))          # all Engineering
print(multi.xs(('Engineering','Alice'))) # specific
""", key="xs1")

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "Filtering & Query":
    inline_run("""
# ── Boolean indexing ──────────────────────────────────────────────
eng_senior = emp[(emp['dept'] == 'Engineering') & (emp['years'] >= 5)]
print("Eng seniors:"); print(eng_senior[['name','salary','years']])

# ── Multiple OR conditions ────────────────────────────────────────
tech = emp[emp['dept'].isin(['Engineering','Finance'])]
print("\\nTech+Finance:"); print(tech['name'].tolist())

# ── NOT condition ─────────────────────────────────────────────────
non_eng = emp[~(emp['dept'] == 'Engineering')]
print("\\nNon-Engineering:", non_eng['name'].tolist())

# ── .query() — SQL-like string ────────────────────────────────────
result = emp.query("dept == 'Engineering' and salary > 85000")
print("\\nQuery result:"); print(result[['name','salary']])

# Variables in query
min_sal = 75000
result2 = emp.query("salary > @min_sal and years > 3")
print("\\nWith variable:"); print(result2[['name','salary','years']])

# ── .isin() ───────────────────────────────────────────────────────
nyc_chicago = emp[emp['city'].isin(['NYC','Chicago'])]
print("\\nNYC or Chicago:", nyc_chicago['name'].tolist())

# ── .between() ────────────────────────────────────────────────────
mid_salary = emp[emp['salary'].between(70000, 90000)]
print("\\nMid salary ($70k-$90k):"); print(mid_salary[['name','salary']])

# ── str.contains / startswith / endswith ─────────────────────────
nyc_city = emp[emp['city'].str.startswith('N')]
print("\\nCities starting with N:", nyc_city['city'].tolist())

# ── .filter() — filter columns or rows by label ───────────────────
print("\\nColumns matching 'e':"); print(emp.filter(like='e').columns.tolist())
print(emp.filter(regex='^[sd]').columns.tolist())  # starts with s or d
""", key="flt1", height=400)

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "Adding & Modifying Columns":
    inline_run("""
import pandas as pd, numpy as np

df = emp.copy()

# ── Direct assignment ─────────────────────────────────────────────
df['monthly'] = (df['salary'] / 12).round(0)
df['annual_bonus'] = df['salary'] * 0.10

# ── Conditional assignment ────────────────────────────────────────
df['level'] = np.where(df['salary'] >= 90000, 'Senior',
              np.where(df['salary'] >= 70000, 'Mid', 'Junior'))

# ── pd.cut — binning numeric data ─────────────────────────────────
df['sal_band'] = pd.cut(df['salary'],
                         bins=[0, 65000, 80000, 95000, 200000],
                         labels=['Low','Mid','High','Top'])
print(df[['name','salary','level','sal_band']].to_string(index=False))

# ── .assign() — method chaining ───────────────────────────────────
df2 = (emp.copy()
       .assign(
           monthly     = lambda x: (x['salary']/12).round(0),
           senior_flag = lambda x: x['salary'] >= 90000,
           name_upper  = lambda x: x['name'].str.upper(),
       ))
print("\\nAssign chain:"); print(df2[['name','name_upper','monthly','senior_flag']].head())

# ── .apply() on rows ──────────────────────────────────────────────
def grade(row):
    if row['salary'] >= 90000 and row['years'] >= 5: return 'A'
    if row['salary'] >= 70000: return 'B'
    return 'C'
df['grade'] = df.apply(grade, axis=1)
print("\\nGrades:"); print(df[['name','salary','years','grade']].to_string(index=False))

# ── .map() on Series (element-wise) ──────────────────────────────
dept_code = {'Engineering':'ENG','HR':'HR','Sales':'SLS','Finance':'FIN'}
df['dept_code'] = df['dept'].map(dept_code)
print("\\nDept codes:"); print(df[['dept','dept_code']].drop_duplicates().to_string(index=False))

# ── Rename columns ────────────────────────────────────────────────
df2 = emp.rename(columns={'salary':'annual_salary','years':'tenure'})
print("\\nRenamed columns:", df2.columns.tolist())

# ── Drop columns ──────────────────────────────────────────────────
df3 = emp.drop(columns=['city'])
print("\\nAfter drop:", df3.columns.tolist())
""", key="mod1", height=440)

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "Sorting & Ranking":
    inline_run("""
# ── sort_values ───────────────────────────────────────────────────
by_sal = emp.sort_values('salary', ascending=False)
print("Top earners:"); print(by_sal[['name','dept','salary']].head(4))

# Multi-column sort
by_dept_sal = emp.sort_values(['dept','salary'], ascending=[True, False])
print("\\nBy dept then salary desc:"); print(by_dept_sal[['name','dept','salary']].head(6))

# ── sort_index ────────────────────────────────────────────────────
emp_idx = emp.set_index('name').sort_index()
print("\\nSorted by name (index):"); print(emp_idx['salary'].head(4))

# ── nlargest / nsmallest ──────────────────────────────────────────
print("\\nTop 3 salaries:"); print(emp.nlargest(3,'salary')[['name','salary']])
print("\\nLowest 3 years:"); print(emp.nsmallest(3,'years')[['name','years','dept']])

# ── rank ──────────────────────────────────────────────────────────
df = emp[['name','dept','salary']].copy()
df['overall_rank'] = df['salary'].rank(ascending=False, method='min').astype(int)
df['dept_rank']    = df.groupby('dept')['salary'].rank(ascending=False, method='min').astype(int)
print("\\nWith ranks:"); print(df.sort_values('dept').to_string(index=False))
# method options: 'average','min','max','first','dense'
""", key="srt1", height=360)

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "GroupBy & Aggregation":
    inline_run("""
# ── Basic groupby ─────────────────────────────────────────────────
print("Mean salary by dept:")
print(emp.groupby('dept')['salary'].mean().round(0))

# ── Multiple aggregations with .agg() ─────────────────────────────
summary = emp.groupby('dept').agg(
    headcount   = ('name',   'count'),
    avg_salary  = ('salary', 'mean'),
    max_salary  = ('salary', 'max'),
    min_salary  = ('salary', 'min'),
    total_payroll = ('salary', 'sum'),
    avg_years   = ('years',  'mean'),
).round(0).reset_index()
print("\\nDepartment summary:"); print(summary.to_string(index=False))

# ── Named aggregations (multiple functions per column) ────────────
agg2 = emp.groupby('dept').agg({'salary': ['mean','std','count'],'years':['mean','max']})
agg2.columns = ['_'.join(c) for c in agg2.columns]   # flatten MultiIndex
print("\\nMulti-agg:"); print(agg2.round(1))

# ── .transform() — broadcast result back to original ─────────────
emp2 = emp.copy()
emp2['dept_avg_sal'] = emp2.groupby('dept')['salary'].transform('mean').round(0)
emp2['pct_of_dept']  = (emp2['salary'] / emp2['dept_avg_sal'] * 100).round(1)
print("\\nSalary vs dept avg:"); print(emp2[['name','dept','salary','dept_avg_sal','pct_of_dept']].to_string(index=False))

# ── .filter() — keep groups meeting condition ─────────────────────
large_depts = emp.groupby('dept').filter(lambda g: len(g) >= 3)
print("\\nDepts with ≥3 members:"); print(large_depts['dept'].unique())

# ── groupby + apply (custom aggregation) ──────────────────────────
def dept_summary(g):
    return pd.Series({
        'headcount': len(g),
        'payroll':   g['salary'].sum(),
        'avg_years': g['years'].mean().round(1)
    })

result = emp.groupby('dept').apply(dept_summary).reset_index()
print("\\nCustom apply:"); print(result.to_string(index=False))

# ── Multi-column groupby ───────────────────────────────────────────
by_dept_city = emp.groupby(['dept','city'])['salary'].agg(['mean','count']).round(0)
print("\\nBy dept & city:"); print(by_dept_city)
""", key="grp1", height=460)

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "Merge, Join & Concat":
    inline_run("""
import pandas as pd

# ── pd.merge() — most flexible ────────────────────────────────────
# INNER JOIN (default)
inner = pd.merge(emp, dept, left_on='dept', right_on='dept_name')
print("INNER JOIN (inner):", inner.shape, "rows")
print(inner[['name','dept','salary','budget']].head(3))

# LEFT JOIN
left = pd.merge(emp, dept, left_on='dept', right_on='dept_name', how='left')
print("\\nLEFT JOIN:", left.shape, "rows")

# RIGHT JOIN
right = pd.merge(emp, dept, left_on='dept', right_on='dept_name', how='right')
print("RIGHT JOIN:", right.shape)

# FULL OUTER JOIN
full = pd.merge(emp, dept, left_on='dept', right_on='dept_name', how='outer')
print("OUTER JOIN:", full.shape)

# ── Merge with suffixes (overlapping column names) ────────────────
df_a = emp[['name','salary']].rename(columns={'salary':'emp_salary'})
df_b = emp[['name','salary']].copy(); df_b['salary'] *= 1.1
merged = pd.merge(df_a, df_b, on='name', suffixes=('_current','_proposed'))
print("\\nWith suffixes:"); print(merged.head(3))

# ── df.join() — join on index ─────────────────────────────────────
emp_idx  = emp.set_index('emp_id')[['name','salary']]
dept_idx = dept.set_index('head_id')[['dept_name','budget']]
joined = emp_idx.join(dept_idx, how='left')
print("\\nJoined on index:"); print(joined.head(3))

# ── pd.concat() — stack rows or columns ───────────────────────────
# Stack rows (UNION ALL)
top5    = emp.nlargest(5,'salary')
bottom5 = emp.nsmallest(5,'salary')
combined = pd.concat([top5, bottom5], ignore_index=True)
print("\\nConcatenated rows:", combined.shape)

# Stack columns
col_concat = pd.concat([emp[['name']], dept[['dept_name']]], axis=1)
print("\\nConcatenated columns:"); print(col_concat.head(3))

# ── merge_asof() — nearest-key merge (time series) ────────────────
sales_sorted = sales.sort_values('date')
emp_dates    = pd.DataFrame({'date': pd.to_datetime(['2024-02-01','2024-05-01']),
                              'event': ['Q1 Review','Q2 Review']})
emp_dates_sorted = emp_dates.sort_values('date')
near = pd.merge_asof(sales_sorted, emp_dates_sorted, on='date', direction='backward')
print("\\nAsof merge:"); print(near[['date','product','event']].head(4))
""", key="mrg1", height=440)

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "Missing Data":
    inline_run("""
import pandas as pd, numpy as np

# Create DataFrame with missing values
df = emp.copy().astype(object)
df.loc[1,'salary'] = np.nan
df.loc[3,'dept']   = np.nan
df.loc[7,'city']   = np.nan

# ── Detection ─────────────────────────────────────────────────────
print("isna() count per column:"); print(df.isna().sum())
print(f"\\nTotal NaN cells: {df.isna().sum().sum()}")
print(f"NaN %: {df.isna().mean().round(3) * 100}")

# ── Rows with any NaN ─────────────────────────────────────────────
print("\\nRows with any NaN:"); print(df[df.isna().any(axis=1)][['name','salary','dept','city']])

# ── dropna ────────────────────────────────────────────────────────
df_drop_rows = df.dropna()              # drop rows with any NaN
df_drop_cols = df.dropna(axis=1)        # drop columns with any NaN
df_thresh    = df.dropna(thresh=6)      # keep rows with ≥6 non-NaN

print(f"\\ndropna rows: {df_drop_rows.shape}, cols: {df_drop_cols.shape}")

# ── fillna ────────────────────────────────────────────────────────
df2 = df.copy()
df2['salary'].fillna(df2['salary'].mean(), inplace=True)   # fill with mean
df2['dept'].fillna('Unknown', inplace=True)
df2['city'].fillna(method='ffill', inplace=True)   # forward fill

# fill with dict
df3 = df.fillna({'salary': 0, 'dept': 'TBD', 'city': 'Remote'})
print("\\nAfter fillna:"); print(df3[['name','salary','dept','city']].head(5))

# ── interpolate — numeric columns ─────────────────────────────────
ts = pd.DataFrame({'val': [1.0, np.nan, np.nan, 4.0, 5.0]})
ts['interpolated'] = ts['val'].interpolate(method='linear')
print("\\nInterpolation:"); print(ts)

# ── Replace specific values with NaN ──────────────────────────────
df_bad = df.replace('N/A', np.nan).replace(-1, np.nan)
""", key="na1", height=420)

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "String Operations (str)":
    callout("Access via <code>df['col'].str.method()</code> — vectorised string operations over entire Series.", "note")
    inline_run("""
# Create string-heavy data
import pandas as pd
df = pd.DataFrame({
    'full_name':  ['alice smith','BOB JONES','Charlie Brown','diana PRINCE'],
    'email':      ['alice@tech.com','bob.jones@corp.org','charlie@tech.com','diana@corp.org'],
    'raw_salary': ['$95,000','$65,000 USD','88000.00','$ 72,500'],
    'skills':     ['Python|SQL|Pandas','Java|Spark|Scala','Python|Pandas|Spark','SQL|Power BI'],
    'code':       ['ENG-001','HR-002','ENG-003','SLS-004'],
})

# ── Case ──────────────────────────────────────────────────────────
print(df['full_name'].str.title())    # Proper Case
print(df['full_name'].str.upper())    # UPPER CASE
print(df['full_name'].str.lower())    # lower case

# ── Strip & Replace ───────────────────────────────────────────────
salary_clean = (df['raw_salary']
    .str.replace(r'[$,\s]', '', regex=True)   # remove $, commas, spaces
    .str.replace(' USD','', regex=False)
    .str.split('.').str[0]                    # remove decimals
    .astype(int))
print("\\nCleaned salaries:", salary_clean.tolist())

# ── Contains / StartsWith / EndsWith ──────────────────────────────
print("\\n@tech emails:", df[df['email'].str.contains('@tech')]['email'].tolist())
print("ENG codes:",      df[df['code'].str.startswith('ENG')]['code'].tolist())

# ── Split ─────────────────────────────────────────────────────────
dept_code = df['code'].str.split('-')
print("\\nSplit dept:", dept_code.str[0].tolist())
print("Split num: ", dept_code.str[1].tolist())

# ── Extract with regex ────────────────────────────────────────────
df['dept_extracted'] = df['code'].str.extract(r'([A-Z]+)')
df['num_extracted']  = df['code'].str.extract(r'(\d+)')
print("\\nExtracted:"); print(df[['code','dept_extracted','num_extracted']])

# ── len / count ───────────────────────────────────────────────────
print("\\nEmail lengths:", df['email'].str.len().tolist())
print("Dots in email:", df['email'].str.count(r'\.').tolist())

# ── split → expand into multiple columns ──────────────────────────
name_split = df['full_name'].str.split(' ', expand=True)
name_split.columns = ['first','last']
print("\\nSplit names:"); print(name_split)

# ── Skills list explosion ──────────────────────────────────────────
skills_df = df[['full_name','skills']].copy()
skills_df['skill'] = skills_df['skills'].str.split('|')
exploded = skills_df.explode('skill')
print("\\nExploded skills:"); print(exploded[['full_name','skill']].head(6))
""", key="str1", height=460)

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "DateTime (dt)":
    inline_run("""
import pandas as pd, numpy as np

df = emp.copy()

# ── pd.to_datetime ────────────────────────────────────────────────
# 'joined' column is already datetime; let's demonstrate conversion
dates = pd.Series(['2024-01-15','2024-07-22','2023-12-01','invalid'], dtype=str)
parsed = pd.to_datetime(dates, errors='coerce')   # NaT for 'invalid'
print("Parsed dates:"); print(parsed)

# ── .dt accessor ──────────────────────────────────────────────────
df['year']    = df['joined'].dt.year
df['month']   = df['joined'].dt.month
df['day']     = df['joined'].dt.day
df['quarter'] = df['joined'].dt.quarter
df['dayname'] = df['joined'].dt.day_name()
df['weekday'] = df['joined'].dt.weekday   # 0=Mon
print("\\nDate components:"); print(df[['name','joined','year','month','quarter','dayname']].head())

# ── Date arithmetic ───────────────────────────────────────────────
now = pd.Timestamp.now()
df['tenure_days']  = (now - df['joined']).dt.days
df['tenure_years'] = (df['tenure_days'] / 365.25).round(1)
print("\\nTenure:"); print(df[['name','joined','tenure_days','tenure_years']].head())

# ── Filtering by date ─────────────────────────────────────────────
post_2020 = df[df['joined'] >= '2020-01-01']
print("\\nJoined after 2020:", post_2020['name'].tolist())

# ── date_range & period_range ──────────────────────────────────────
monthly = pd.date_range(start='2024-01-01', periods=6, freq='MS')  # Month Start
print("\\nMonthly dates:", monthly.tolist())

# ── resample (time series aggregation) ────────────────────────────
ts = sales.set_index('date').sort_index()
monthly_sales = ts['amount'].resample('ME').sum()   # Month End
print("\\nMonthly sales (resample):"); print(monthly_sales)

# ── shift ─────────────────────────────────────────────────────────
ts2 = ts[['amount']].copy()
ts2['prev_month'] = ts2['amount'].shift(1)
ts2['pct_change'] = ts2['amount'].pct_change().round(3)
print("\\nWith shift:"); print(ts2)
""", key="dt_1", height=440)

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "Reshaping & Pivot":
    inline_run("""
import pandas as pd

# ── pivot_table ───────────────────────────────────────────────────
pt = emp.pivot_table(
    index='dept',
    columns='city',
    values='salary',
    aggfunc='mean',
    fill_value=0,
    margins=True,      # adds row/col totals
    margins_name='Total'
).round(0)
print("Pivot table — Avg Salary by Dept & City:"); print(pt)

# ── melt — wide → long format ─────────────────────────────────────
wide = pd.DataFrame({
    'dept':    ['Eng','HR','Sales'],
    'Q1_rev':  [120000, 40000, 90000],
    'Q2_rev':  [135000, 42000, 105000],
    'Q3_rev':  [150000, 45000, 115000],
})
long = pd.melt(wide, id_vars='dept', var_name='quarter', value_name='revenue')
print("\\nMelted (wide→long):"); print(long)

# ── pivot — long → wide format ────────────────────────────────────
back_wide = long.pivot(index='dept', columns='quarter', values='revenue')
print("\\nPivoted back (long→wide):"); print(back_wide)

# ── stack / unstack — MultiIndex reshaping ────────────────────────
stacked = back_wide.stack()
print("\\nStacked:"); print(stacked.head())
unstacked = stacked.unstack()
print("\\nUnstacked:"); print(unstacked)

# ── pd.crosstab — frequency table ────────────────────────────────
ct = pd.crosstab(emp['dept'], emp['city'], margins=True)
print("\\nCrosstab — dept vs city:"); print(ct)

# ── explode — list column to rows ─────────────────────────────────
df = pd.DataFrame({'name':['Alice','Bob'],'skills':[['Python','SQL'],['Java','Spark']]})
print("\\nExploded:"); print(df.explode('skills'))
""", key="piv1", height=440)

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "Window Functions":
    inline_run("""
import pandas as pd

# ── rolling() — sliding window ────────────────────────────────────
ts = sales.sort_values('date').set_index('date')[['amount']]
ts['rolling_3'] = ts['amount'].rolling(window=3).mean().round(0)
ts['rolling_5'] = ts['amount'].rolling(window=5).sum()
ts['rolling_max'] = ts['amount'].rolling(3).max()
print("Rolling windows:"); print(ts)

# ── expanding() — growing window (cumulative) ─────────────────────
ts2 = ts[['amount']].copy()
ts2['cumulative_sum']  = ts2['amount'].expanding().sum()
ts2['cumulative_mean'] = ts2['amount'].expanding().mean().round(0)
ts2['cumulative_max']  = ts2['amount'].expanding().max()
print("\\nExpanding (cumulative):"); print(ts2)

# ── ewm() — exponential weighted ─────────────────────────────────
ts3 = ts[['amount']].copy()
ts3['ewm_mean'] = ts3['amount'].ewm(span=3).mean().round(0)
print("\\nEWM:"); print(ts3)

# ── rank within group (pandas equivalent of SQL RANK OVER) ────────
df = emp.copy()
df['dept_sal_rank'] = df.groupby('dept')['salary'].rank(ascending=False, method='dense').astype(int)
df['dept_year_rank']= df.groupby('dept')['years'].rank(ascending=False, method='dense').astype(int)
print("\\nRank within dept:"); print(df[['name','dept','salary','dept_sal_rank']].sort_values(['dept','dept_sal_rank']).to_string(index=False))

# ── cumsum / cumprod / cummax / cummin ────────────────────────────
ts4 = ts[['amount']].copy()
ts4['cumsum']  = ts4['amount'].cumsum()
ts4['cummax']  = ts4['amount'].cummax()
print("\\ncumulative ops:"); print(ts4)
""", key="win1", height=440)

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "Apply & Transform":
    inline_run("""
import pandas as pd, numpy as np

# ── .apply() on DataFrame (axis=1 for rows) ─────────────────────
def classify_employee(row):
    if row['salary'] >= 90000 and row['years'] >= 5:
        return 'A-Player'
    elif row['salary'] >= 70000:
        return 'Solid'
    else:
        return 'Developing'

emp['class'] = emp.apply(classify_employee, axis=1)
print("Classified:"); print(emp[['name','salary','years','class']].head())

# ── .apply() on Series (element-wise) ────────────────────────────
emp['name_len'] = emp['name'].apply(len)
emp['sal_fmt']  = emp['salary'].apply(lambda s: f"${s:,}")
print("\\nElement apply:"); print(emp[['name','name_len','sal_fmt']].head())

# ── .map() — replace values using dict or function (Series only) ─
dept_map = {'Engineering':'ENG','HR':'HR','Sales':'SLS','Finance':'FIN'}
emp['dept_code'] = emp['dept'].map(dept_map)

# .map() with function
emp['sal_bracket'] = emp['salary'].map(
    lambda s: 'High' if s>=90000 else ('Mid' if s>=65000 else 'Low')
)
print("\\nMap:"); print(emp[['dept','dept_code','sal_bracket']].drop_duplicates())

# ── .transform() — same shape as input (for GroupBy use) ─────────
emp['dept_mean'] = emp.groupby('dept')['salary'].transform('mean').round(0)
emp['z_score']   = emp.groupby('dept')['salary'].transform(
    lambda g: (g - g.mean()) / g.std()
).round(2)
print("\\nTransform (z-score):"); print(emp[['name','dept','salary','dept_mean','z_score']].to_string(index=False))

# ── .pipe() — chain custom functions ─────────────────────────────
def add_monthly(df):
    df['monthly'] = (df['salary'] / 12).round(0)
    return df

def flag_senior(df, threshold=90000):
    df['senior'] = df['salary'] >= threshold
    return df

result = emp.copy().pipe(add_monthly).pipe(flag_senior, threshold=85000)
print("\\nPipe chain:"); print(result[['name','salary','monthly','senior']].head())
""", key="apl1", height=440)

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "Input / Output (I/O)":
    inline_run("""
import pandas as pd, io, json

# ── CSV ───────────────────────────────────────────────────────────
# Read
csv_str = emp.to_csv(index=False)
df_read = pd.read_csv(io.StringIO(csv_str))
print(f"Read CSV: {df_read.shape}")

# Read options
# pd.read_csv('file.csv', sep=';', header=0, skiprows=1,
#             usecols=['name','salary'], dtype={'salary':float},
#             na_values=['N/A','null'], parse_dates=['date'])

# Write
output = io.StringIO()
emp.to_csv(output, index=False, float_format='%.2f')
print("CSV written:", len(output.getvalue()), "chars")

# ── JSON ──────────────────────────────────────────────────────────
json_str = emp[['name','dept','salary']].head(3).to_json(orient='records', indent=2)
print("\\nJSON (records orient):"); print(json_str[:150])

# orient options: 'records','columns','index','split','table','values'
df_json = pd.read_json(io.StringIO(json_str))
print(f"\\nRead JSON: {df_json.shape}")

# ── Excel (needs openpyxl) ────────────────────────────────────────
# emp.to_excel('output.xlsx', index=False, sheet_name='Employees')
# df = pd.read_excel('data.xlsx', sheet_name='Sheet1', skiprows=1)

# ── Parquet (needs pyarrow) ───────────────────────────────────────
# emp.to_parquet('data.parquet', compression='snappy')
# df = pd.read_parquet('data.parquet', columns=['name','salary'])

# ── SQL ───────────────────────────────────────────────────────────
import sqlite3
conn = sqlite3.connect(':memory:')
emp.to_sql('employees', conn, index=False, if_exists='replace')
result = pd.read_sql("SELECT dept, AVG(salary) AS avg_sal FROM employees GROUP BY dept", conn)
print("\\nFrom SQL:"); print(result.round(0))
conn.close()

# ── Clipboard (interactive, commented out here) ───────────────────
# df.to_clipboard()      # copy to clipboard
# df = pd.read_clipboard() # paste from clipboard

# ── to_dict ──────────────────────────────────────────────────────
print("\\nto_dict records:"); print(emp[['name','salary']].head(2).to_dict('records'))
print("to_dict list:")
print(emp[['name','salary']].head(2).to_dict('list'))
""", key="io1", height=440)

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "Categorical & Dtype Ops":
    inline_run("""
import pandas as pd, numpy as np

# ── Dtypes and casting ────────────────────────────────────────────
df = emp.copy()
print("Original dtypes:"); print(df.dtypes)

# Downcast numerics (save memory)
df['salary'] = pd.to_numeric(df['salary'], downcast='integer')
df['years']  = df['years'].astype('int8')   # very small int
print("\\nOptimized dtypes:"); print(df.dtypes)
print(f"Memory: {df.memory_usage(deep=True).sum():,} bytes")

# ── Categorical — huge memory saving for repeated strings ─────────
df['dept_cat'] = df['dept'].astype('category')
df['city_cat'] = df['city'].astype('category')
print("\\nCategory dtypes:"); print(df[['dept','dept_cat']].dtypes)
print("Category codes:", df['dept_cat'].cat.codes.tolist())
print("Categories:",     df['dept_cat'].cat.categories.tolist())

# Add category
df['dept_cat'] = df['dept_cat'].cat.add_categories('DataEng')
print("\\nAdded category:", df['dept_cat'].cat.categories.tolist())

# Ordered categorical (for comparison)
from pandas import CategoricalDtype
level_order = CategoricalDtype(['Junior','Mid','Senior'], ordered=True)
df['level'] = pd.cut(df['salary'],[0,65000,90000,200000],labels=['Junior','Mid','Senior'])
df['level'] = df['level'].astype(level_order)
print("\\nOrdered levels:"); print(df.sort_values('level')[['name','salary','level']])

# ── pd.to_numeric, pd.to_datetime ────────────────────────────────
messy = pd.Series(['1000','2000','bad','3000'])
clean = pd.to_numeric(messy, errors='coerce')
print("\\nto_numeric:", clean.tolist())

# ── select_dtypes ─────────────────────────────────────────────────
num_cols = df.select_dtypes(include=['number']).columns.tolist()
str_cols = df.select_dtypes(include=['object','category']).columns.tolist()
print("\\nNumeric cols:", num_cols)
print("String cols:", str_cols)
""", key="cat1", height=420)

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "pd.* Utility Functions":
    inline_run("""
import pandas as pd, numpy as np

# ── pd.concat ─────────────────────────────────────────────────────
df1 = pd.DataFrame({'a':[1,2],'b':[3,4]})
df2 = pd.DataFrame({'a':[5,6],'b':[7,8]})
print("concat rows:"); print(pd.concat([df1,df2], ignore_index=True))

# ── pd.merge ──────────────────────────────────────────────────────
print("\\nmerge:"); print(pd.merge(emp[['emp_id','name']], dept, left_on='emp_id', right_on='head_id'))

# ── pd.cut — bin continuous data ─────────────────────────────────
cuts = pd.cut(emp['salary'], bins=4, labels=['Q1','Q2','Q3','Q4'])
print("\\npd.cut quartiles:"); print(pd.value_counts(cuts).sort_index())

# ── pd.qcut — equal-frequency bins ───────────────────────────────
qcuts = pd.qcut(emp['salary'], q=4, labels=['Low','Mid','High','Top'])
print("pd.qcut:"); print(pd.value_counts(qcuts).sort_index())

# ── pd.get_dummies — one-hot encoding ────────────────────────────
dummies = pd.get_dummies(emp['dept'], prefix='dept', drop_first=False)
print("\\nOne-hot encoding:"); print(dummies.head())

# ── pd.melt ───────────────────────────────────────────────────────
wide = pd.DataFrame({'name':['Alice','Bob'],'Q1':[10,20],'Q2':[15,25]})
print("\\npd.melt:"); print(pd.melt(wide, id_vars='name', var_name='quarter', value_name='sales'))

# ── pd.pivot_table ────────────────────────────────────────────────
pt = pd.pivot_table(emp, values='salary', index='dept', aggfunc=['mean','count']).round(0)
print("\\nPivot table:"); print(pt)

# ── pd.crosstab ───────────────────────────────────────────────────
print("\\nCrosstab:"); print(pd.crosstab(emp['dept'], emp['city']))

# ── pd.isna / pd.notna ───────────────────────────────────────────
print("\\nAny NaN:", pd.isna(emp).any().any())

# ── pd.json_normalize ─────────────────────────────────────────────
nested = [{'id':1,'info':{'name':'Alice','dept':'Eng'}},
          {'id':2,'info':{'name':'Bob','dept':'HR'}}]
print("\\nJSON normalize:"); print(pd.json_normalize(nested))
""", key="pd_util", height=440)
