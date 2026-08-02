"""PyDE — Python for Data Engineers · Home Page"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from utils import apply_css, get_data

import streamlit as st

st.set_page_config(
    page_title="PyDE — Python for Data Engineers",
    page_icon="🐍",
    layout="wide",
    initial_sidebar_state="expanded",
)
apply_css()

# ─── Sidebar branding ─────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
<div style='text-align:center;padding:8px 0 16px'>
  <div style='font-size:2.4rem'>🐍</div>
  <div style='font-weight:900;font-size:1.1rem;letter-spacing:-.3px'>PyDE</div>
  <div style='font-size:.74rem;opacity:.5;margin-top:2px'>Python for Data Engineers</div>
</div>""", unsafe_allow_html=True)

# ─── Hero ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
  <div style="display:flex;align-items:center;gap:14px;margin-bottom:12px">
    <div style="font-size:2.8rem;line-height:1">🐍</div>
    <div>
      <h1 style="margin:0">PyDE — Python for Data Engineers</h1>
      <p style="margin:5px 0 0">Complete notes · runnable examples · interactive playground</p>
    </div>
  </div>
  <div style="display:flex;flex-wrap:wrap;gap:8px;margin-top:8px">
    <span style="background:rgba(255,255,255,.16);padding:4px 12px;border-radius:100px;font-size:.78rem;font-weight:600">🐍 Python</span>
    <span style="background:rgba(255,255,255,.16);padding:4px 12px;border-radius:100px;font-size:.78rem;font-weight:600">🐼 Pandas</span>
    <span style="background:rgba(255,255,255,.16);padding:4px 12px;border-radius:100px;font-size:.78rem;font-weight:600">⚡ PySpark</span>
    <span style="background:rgba(255,255,255,.16);padding:4px 12px;border-radius:100px;font-size:.78rem;font-weight:600">🗄️ SQL</span>
    <span style="background:rgba(255,255,255,.16);padding:4px 12px;border-radius:100px;font-size:.78rem;font-weight:600">🎮 Live Playground</span>
  </div>
</div>
""", unsafe_allow_html=True)

# ─── Metrics row ──────────────────────────────────────────────────────────────
m1, m2, m3, m4, m5 = st.columns(5)
m1.metric("🐍 Python",     "18 Topics",   "Basics → OOP → Advanced")
m2.metric("🐼 Pandas",     "50+ APIs",    "Every method covered")
m3.metric("⚡ PySpark",    "15 Topics",   "RDD → DataFrames → SQL")
m4.metric("🗄️ SQL",        "13 Topics",   "Live DuckDB runner")
m5.metric("🎮 Playground", "14 Snippets", "Executes on your machine")

st.markdown("---")

# ─── Module cards ─────────────────────────────────────────────────────────────
st.markdown("### 📚 Learning Modules")
c1, c2 = st.columns(2)

MODULES = [
    ("🐍", "Python Complete",
     "Data types · Collections · OOP · Decorators · Generators · Type hints · Regex · Datetime",
     "badge-blue", "1_Python"),
    ("🐼", "Pandas — All APIs",
     "pd.* · df.* · loc/iloc · groupby · merge · str · dt · pivot · rolling · I/O",
     "badge-green", "2_Pandas"),
    ("⚡", "PySpark",
     "SparkSession · RDDs · DataFrames · Spark SQL · Window functions · Read/Write · Performance",
     "badge-amber", "3_Spark"),
    ("🗄️", "SQL + Query Builder",
     "DDL · DML · SELECT · JOINs · CTEs · Window functions · Live DuckDB runner",
     "badge-purple", "4_SQL"),
]

for i, (icon, title, desc, badge, page) in enumerate(MODULES):
    with (c1 if i % 2 == 0 else c2):
        st.markdown(f"""<div class="mod-card">
  <span class="mc-icon">{icon}</span>
  <h3>{title} &nbsp;<span class="badge {badge}">Notes + Code</span></h3>
  <p>{desc}</p>
</div>""", unsafe_allow_html=True)
        st.page_link(f"pages/{page}.py", label=f"→ Open {title}")
        st.markdown("<div style='height:6px'></div>", unsafe_allow_html=True)

# ─── Playground card ──────────────────────────────────────────────────────────
st.markdown("""<div class="mod-card" style="border-color:rgba(34,197,94,.4);margin-top:4px">
  <span class="mc-icon">🎮</span>
  <h3>Live Playground &nbsp;<span class="badge badge-green">Runs on your machine</span></h3>
  <p>Python · Pandas · SQL in one editor — write code, hit Run, see output instantly.
  Errors shown with auto-fix suggestions. 14 ready-made code snippets. Export results as CSV.</p>
</div>""", unsafe_allow_html=True)
st.page_link("pages/5_Playground.py", label="→ Open Playground")

st.markdown("---")

# ─── Quick reference ──────────────────────────────────────────────────────────
st.markdown("### 🗄️ SQL ↔ Pandas Quick Reference")

is_dark  = st.session_state.get("_theme", "Dark") == "Dark"
sql_col  = "#60a5fa" if is_dark else "#1d4ed8"
pd_col   = "#34d399" if is_dark else "#065f46"
desc_col = "#9ca3af" if is_dark else "#6b7280"

rows = "".join(
    f"<tr>"
    f"<td style='color:{sql_col};font-family:Fira Code,monospace;font-size:.79rem;padding:7px 14px'>{s}</td>"
    f"<td style='color:{pd_col};font-family:Fira Code,monospace;font-size:.79rem;padding:7px 14px'>{p}</td>"
    f"<td style='color:{desc_col};font-size:.78rem;padding:7px 14px'>{d}</td></tr>"
    for s, p, d in [
        ("SELECT * FROM emp",                "emp",                                        "All rows"),
        ("SELECT name, salary FROM emp",     "emp[['name','salary']]",                    "Select cols"),
        ("WHERE dept = 'Engineering'",       "emp[emp['dept'] == 'Engineering']",         "Equality"),
        ("WHERE salary BETWEEN 70k AND 90k", "emp[emp['salary'].between(70000,90000)]",   "Range"),
        ("WHERE dept IN ('Eng','HR')",       "emp[emp['dept'].isin(['Eng','HR'])]",       "In list"),
        ("WHERE name LIKE '%li%'",           "emp[emp['name'].str.contains('li')]",       "Contains"),
        ("WHERE A AND B",                    "emp[(cond_A) & (cond_B)]",                  "AND"),
        ("WHERE A OR B",                     "emp[(cond_A) | (cond_B)]",                  "OR"),
        ("ORDER BY salary DESC",             "emp.sort_values('salary',ascending=False)", "Sort"),
        ("GROUP BY dept",                    "emp.groupby('dept')",                        "Group"),
        ("AVG(salary)",                      "['salary'].mean()",                          "Average"),
        ("COUNT(*) / SUM(sal)",              ".count() / .sum()",                          "Count/Sum"),
        ("HAVING AVG(salary) > 80000",       ".groupby().filter(lambda g:…)",             "Filter groups"),
        ("LIMIT 5",                          "emp.head(5)",                                "First N rows"),
        ("INNER JOIN dept ON …",             "pd.merge(emp, dept, on='key')",             "Join"),
        ("LEFT JOIN",                        "pd.merge(…, how='left')",                   "Left join"),
        ("IS NULL",                          ".isna()",                                    "Null check"),
        ("COALESCE(col, 0)",                 ".fillna(0)",                                 "Fill null"),
        ("ROW_NUMBER() OVER (…)",            ".rank(method='first')",                      "Rank"),
        ("SUM() OVER (ORDER BY …)",          ".expanding().sum()",                         "Running sum"),
        ("AVG() OVER (ROWS 2 PRECEDING)",    ".rolling(3).mean()",                         "Moving avg"),
    ]
)
st.markdown(f"""<table class='eq-table'>
  <tr><th>SQL</th><th>Pandas Equivalent</th><th>Description</th></tr>{rows}
</table>""", unsafe_allow_html=True)

st.markdown("---")

# ─── Sample data preview ─────────────────────────────────────────────────────
st.markdown("### 📂 Pre-loaded Sample Data")
st.caption("Available in every code block: `emp` · `dept` · `sales`")
emp, dept, sales = get_data()

t1, t2, t3 = st.tabs(["👤 emp (employees)", "🏢 dept (departments)", "💰 sales (records)"])
with t1:
    ca, cb = st.columns([3, 1])
    with ca: st.dataframe(emp, use_container_width=True, height=265)
    with cb:
        st.metric("Rows", emp.shape[0])
        st.metric("Columns", emp.shape[1])
        st.caption("\n".join(f"• {c}" for c in emp.columns))
with t2:
    ca, cb = st.columns([3, 1])
    with ca: st.dataframe(dept, use_container_width=True, height=200)
    with cb:
        st.metric("Rows", dept.shape[0])
        st.metric("Columns", dept.shape[1])
with t3:
    ca, cb = st.columns([3, 1])
    with ca: st.dataframe(sales, use_container_width=True, height=280)
    with cb:
        st.metric("Rows", sales.shape[0])
        st.metric("Columns", sales.shape[1])

st.markdown("---")
st.caption("💡 Run: `cd pythonModule && python -m streamlit run Home.py`")
