"""
Shared utilities: CSS, sample data, code executor, error suggestions.
Import in every page with:
    import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
    from utils import CSS, get_data, run_code, sql_run, ERROR_MAP
"""

import io, contextlib, traceback, re, sys
import pandas as pd
import numpy as np
import streamlit as st

# ─── THEME SYSTEM ─────────────────────────────────────────────────────────────
_DARK = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Fira+Code:wght@400;500;600&display=swap');

/* ── Base ── */
html, body, [class*="css"] { font-family:'Inter',sans-serif !important; }
.main .block-container { padding-top:1.5rem !important; max-width:1380px !important; }
[data-testid="stAppViewContainer"] { background:#0f0f1a !important; }
[data-testid="stHeader"] { background:rgba(15,15,26,.92) !important;
    backdrop-filter:blur(12px); border-bottom:1px solid rgba(99,102,241,.15) !important; }

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background:linear-gradient(180deg,#131328 0%,#0f0f1a 100%) !important;
    border-right:1px solid rgba(99,102,241,.18) !important;
}
[data-testid="stSidebar"] label { color:#94a3b8 !important; font-size:.82rem !important; }
[data-testid="stSidebar"] .stRadio label { color:#c4c9d4 !important; font-size:.88rem !important; }

/* ── Metrics ── */
[data-testid="metric-container"] {
    background:#1a1a2e !important; border:1px solid rgba(99,102,241,.22) !important;
    border-radius:12px !important; padding:14px 18px !important;
}
[data-testid="stMetricValue"] { color:#e2e8f0 !important; font-weight:800 !important; }
[data-testid="stMetricLabel"] { color:#8892a4 !important; }

/* ── Tabs ── */
.stTabs [data-baseweb="tab-list"] {
    background:#1a1a2e !important; border-radius:10px !important;
    padding:4px !important; gap:2px !important;
}
.stTabs [data-baseweb="tab"] {
    background:transparent !important; color:#94a3b8 !important;
    border-radius:8px !important; padding:7px 16px !important;
    font-size:.85rem !important; font-weight:500 !important;
}
.stTabs [aria-selected="true"] {
    background:linear-gradient(135deg,#4f46e5,#7c3aed) !important;
    color:#fff !important; font-weight:700 !important;
}

/* ── Expander ── */
[data-testid="stExpander"] {
    background:#1a1a2e !important; border:1px solid rgba(99,102,241,.18) !important;
    border-radius:10px !important; margin-bottom:8px !important;
}
[data-testid="stExpander"] summary { color:#c4cfe4 !important; font-weight:600 !important; }

/* ── Buttons ── */
.stButton > button {
    background:linear-gradient(135deg,#4f46e5,#7c3aed) !important;
    color:#fff !important; border:none !important; border-radius:8px !important;
    font-weight:600 !important; padding:6px 18px !important;
    transition:all .2s !important;
}
.stButton > button:hover {
    transform:translateY(-1px) !important;
    box-shadow:0 8px 20px rgba(99,102,241,.4) !important;
}

/* ── Select / Radio ── */
.stSelectbox select, .stSelectbox > div > div {
    background:#1a1a2e !important; border-color:rgba(99,102,241,.25) !important;
    color:#e2e8f0 !important;
}

/* ── Divider ── */
hr { border-color:rgba(99,102,241,.18) !important; }

/* ── DataFrame ── */
[data-testid="stDataFrame"] { border-radius:10px !important; overflow:hidden !important; }
.dvn-scroller { background:#1a1a2e !important; }

/* ── Code block (st.code) ── */
[data-testid="stCodeBlock"] pre {
    background:#0d1117 !important; border:1px solid rgba(99,102,241,.12) !important;
    border-radius:10px !important;
}

/* ── Text area (code editor) ── */
.stTextArea textarea {
    font-family:'Fira Code',monospace !important;
    font-size:13.5px !important; line-height:1.65 !important;
    background:#0d1117 !important; color:#e6edf3 !important;
    border:1px solid rgba(99,102,241,.3) !important;
    border-radius:8px !important;
}
.stTextArea textarea:focus { border-color:#6366f1 !important;
    box-shadow:0 0 0 2px rgba(99,102,241,.2) !important; }

/* ── Caption / small text ── */
.stCaption { color:#64748b !important; }

/* ─── CUSTOM COMPONENTS ───────────────────────────────────────────────── */
.hero {
    background:linear-gradient(135deg,#1a1040 0%,#2d1b69 55%,#1e3a5f 100%);
    border:1px solid rgba(99,102,241,.3); border-radius:16px;
    padding:32px 40px; margin-bottom:20px; color:#fff;
    box-shadow:0 8px 40px rgba(99,102,241,.15);
}
.hero h1 { font-size:2rem; font-weight:900; margin:0 0 6px; letter-spacing:-.5px; }
.hero p  { font-size:.95rem; opacity:.78; margin:0; line-height:1.6; }

.mod-card {
    background:#1a1a2e; border:1px solid rgba(99,102,241,.2);
    border-radius:14px; padding:22px 24px;
    transition:all .25s; height:100%;
}
.mod-card:hover {
    border-color:#6366f1; background:#1e1e38;
    transform:translateY(-3px); box-shadow:0 12px 32px rgba(99,102,241,.2);
}
.mod-card .mc-icon { font-size:1.8rem; margin-bottom:10px; display:block; }
.mod-card h3 { font-size:1rem; font-weight:800; margin:0 0 6px; color:#e2e8f0; }
.mod-card p  { font-size:.82rem; color:#8892a4; margin:0; line-height:1.55; }
.mod-card .mc-tag {
    display:inline-block; margin-top:10px; padding:3px 10px; border-radius:100px;
    font-size:.7rem; font-weight:700; letter-spacing:.3px;
}

.sec-hdr {
    font-size:1.15rem; font-weight:800; margin:22px 0 10px;
    padding-bottom:8px; border-bottom:2px solid rgba(99,102,241,.3);
    color:#e2e8f0;
}
.note   { background:rgba(99,102,241,.1);  border-left:4px solid #6366f1;
          border-radius:0 8px 8px 0; padding:10px 14px; margin:8px 0;
          font-size:.88rem; color:#c4d4f0; }
.tip    { background:rgba(34,197,94,.09);  border-left:4px solid #22c55e;
          border-radius:0 8px 8px 0; padding:10px 14px; margin:8px 0;
          font-size:.88rem; color:#a7f3c0; }
.warn   { background:rgba(251,191,36,.1);  border-left:4px solid #fbbf24;
          border-radius:0 8px 8px 0; padding:10px 14px; margin:8px 0;
          font-size:.88rem; color:#fde68a; }
.danger { background:rgba(239,68,68,.1);   border-left:4px solid #ef4444;
          border-radius:0 8px 8px 0; padding:10px 14px; margin:8px 0;
          font-size:.88rem; color:#fca5a5; }

.eq-table { width:100%; border-collapse:collapse; font-size:.82rem; margin:10px 0;
            border-radius:8px; overflow:hidden; }
.eq-table th { background:rgba(99,102,241,.22); padding:9px 14px;
               border:1px solid rgba(99,102,241,.2); color:#a5b4fc; font-weight:700; }
.eq-table td { padding:8px 14px; border:1px solid rgba(99,102,241,.1);
               font-family:'Fira Code',monospace; font-size:.79rem; color:#c4d4f0; }
.eq-table tr:nth-child(even) td { background:rgba(99,102,241,.05); }

.out-box { background:#0d1117; border:1px solid rgba(255,255,255,.08);
           border-radius:10px; padding:16px 18px;
           font-family:'Fira Code',monospace; font-size:.83rem;
           white-space:pre-wrap; color:#e6edf3; max-height:420px; overflow:auto;
           line-height:1.6; }
.err-box { background:rgba(239,68,68,.06); border:1px solid rgba(239,68,68,.3);
           border-radius:10px; padding:12px 16px;
           font-family:'Fira Code',monospace; font-size:.8rem;
           color:#fca5a5; white-space:pre-wrap; }
.sug-box { background:rgba(251,191,36,.07); border:1px solid rgba(251,191,36,.25);
           border-radius:10px; padding:12px 16px; color:#fde68a;
           font-size:.85rem; margin-top:8px; line-height:1.6; }

.badge { display:inline-block; padding:3px 10px; border-radius:100px;
         font-size:.7rem; font-weight:700; }
.badge-blue   { background:rgba(59,130,246,.18); color:#60a5fa; border:1px solid rgba(59,130,246,.3); }
.badge-green  { background:rgba(34,197,94,.14);  color:#22c55e; border:1px solid rgba(34,197,94,.3); }
.badge-amber  { background:rgba(251,191,36,.14); color:#f59e0b; border:1px solid rgba(251,191,36,.3); }
.badge-red    { background:rgba(239,68,68,.12);  color:#f87171; border:1px solid rgba(239,68,68,.28); }
.badge-purple { background:rgba(139,92,246,.18); color:#a78bfa; border:1px solid rgba(139,92,246,.3); }

.prog-bar  { height:5px; border-radius:3px; background:rgba(255,255,255,.08); margin:4px 0 10px; }
.prog-fill { height:100%; border-radius:3px; background:linear-gradient(90deg,#6366f1,#8b5cf6); }

#MainMenu, footer { visibility:hidden; }
</style>
"""

_LIGHT = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Fira+Code:wght@400;500;600&display=swap');

html, body, [class*="css"] { font-family:'Inter',sans-serif !important; }
.main .block-container { padding-top:1.5rem !important; max-width:1380px !important; }
[data-testid="stAppViewContainer"] { background:#f4f6fb !important; }
[data-testid="stHeader"] { background:rgba(255,255,255,.92) !important;
    backdrop-filter:blur(12px); border-bottom:1px solid #e2e8f0 !important; }

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background:#ffffff !important;
    border-right:1px solid #e2e8f0 !important;
    box-shadow:2px 0 12px rgba(0,0,0,.06) !important;
}
[data-testid="stSidebar"] label { color:#64748b !important; font-size:.82rem !important; }
[data-testid="stSidebar"] .stRadio label { color:#374151 !important; font-size:.88rem !important; }

/* ── Metrics ── */
[data-testid="metric-container"] {
    background:#ffffff !important; border:1px solid #e2e8f0 !important;
    border-radius:12px !important; padding:14px 18px !important;
    box-shadow:0 2px 8px rgba(0,0,0,.06) !important;
}
[data-testid="stMetricValue"] { color:#1e293b !important; font-weight:800 !important; }
[data-testid="stMetricLabel"] { color:#64748b !important; }

/* ── Tabs ── */
.stTabs [data-baseweb="tab-list"] {
    background:#e8ecf4 !important; border-radius:10px !important;
    padding:4px !important; gap:2px !important;
}
.stTabs [data-baseweb="tab"] {
    background:transparent !important; color:#64748b !important;
    border-radius:8px !important; padding:7px 16px !important;
    font-size:.85rem !important; font-weight:500 !important;
}
.stTabs [aria-selected="true"] {
    background:linear-gradient(135deg,#4f46e5,#7c3aed) !important;
    color:#fff !important; font-weight:700 !important;
}

/* ── Expander ── */
[data-testid="stExpander"] {
    background:#ffffff !important; border:1px solid #e2e8f0 !important;
    border-radius:10px !important; margin-bottom:8px !important;
    box-shadow:0 2px 6px rgba(0,0,0,.04) !important;
}
[data-testid="stExpander"] summary { color:#334155 !important; font-weight:600 !important; }

/* ── Buttons ── */
.stButton > button {
    background:linear-gradient(135deg,#4f46e5,#7c3aed) !important;
    color:#fff !important; border:none !important; border-radius:8px !important;
    font-weight:600 !important; padding:6px 18px !important;
    transition:all .2s !important;
}
.stButton > button:hover {
    transform:translateY(-1px) !important;
    box-shadow:0 8px 20px rgba(79,70,229,.35) !important;
}

/* ── Text area ── */
.stTextArea textarea {
    font-family:'Fira Code',monospace !important;
    font-size:13.5px !important; line-height:1.65 !important;
    background:#f6f8fa !important; color:#24292f !important;
    border:1px solid #d0d7de !important; border-radius:8px !important;
}
.stTextArea textarea:focus { border-color:#4f46e5 !important;
    box-shadow:0 0 0 2px rgba(79,70,229,.15) !important; }

/* ── Code block ── */
[data-testid="stCodeBlock"] pre {
    background:#f6f8fa !important; border:1px solid #d0d7de !important;
    border-radius:10px !important;
}

hr { border-color:#e2e8f0 !important; }
.stCaption { color:#94a3b8 !important; }

/* ─── CUSTOM COMPONENTS ───────────────────────────────────────────────── */
.hero {
    background:linear-gradient(135deg,#4f46e5 0%,#7c3aed 55%,#0ea5e9 100%);
    border-radius:16px; padding:32px 40px; margin-bottom:20px; color:#fff;
    box-shadow:0 8px 40px rgba(79,70,229,.25);
}
.hero h1 { font-size:2rem; font-weight:900; margin:0 0 6px; letter-spacing:-.5px; }
.hero p  { font-size:.95rem; opacity:.85; margin:0; line-height:1.6; }

.mod-card {
    background:#ffffff; border:1px solid #e2e8f0;
    border-radius:14px; padding:22px 24px;
    transition:all .25s; height:100%;
    box-shadow:0 2px 8px rgba(0,0,0,.06);
}
.mod-card:hover {
    border-color:#6366f1; background:#f9f8ff;
    transform:translateY(-3px); box-shadow:0 12px 28px rgba(99,102,241,.18);
}
.mod-card .mc-icon { font-size:1.8rem; margin-bottom:10px; display:block; }
.mod-card h3 { font-size:1rem; font-weight:800; margin:0 0 6px; color:#1e293b; }
.mod-card p  { font-size:.82rem; color:#64748b; margin:0; line-height:1.55; }

.sec-hdr {
    font-size:1.15rem; font-weight:800; margin:22px 0 10px;
    padding-bottom:8px; border-bottom:2px solid rgba(99,102,241,.25);
    color:#1e293b;
}
.note   { background:rgba(99,102,241,.08);  border-left:4px solid #6366f1;
          border-radius:0 8px 8px 0; padding:10px 14px; margin:8px 0;
          font-size:.88rem; color:#3730a3; }
.tip    { background:rgba(34,197,94,.07);   border-left:4px solid #22c55e;
          border-radius:0 8px 8px 0; padding:10px 14px; margin:8px 0;
          font-size:.88rem; color:#166534; }
.warn   { background:rgba(251,191,36,.09);  border-left:4px solid #f59e0b;
          border-radius:0 8px 8px 0; padding:10px 14px; margin:8px 0;
          font-size:.88rem; color:#92400e; }
.danger { background:rgba(239,68,68,.08);   border-left:4px solid #ef4444;
          border-radius:0 8px 8px 0; padding:10px 14px; margin:8px 0;
          font-size:.88rem; color:#991b1b; }

.eq-table { width:100%; border-collapse:collapse; font-size:.82rem; margin:10px 0;
            border-radius:8px; overflow:hidden; }
.eq-table th { background:rgba(99,102,241,.12); padding:9px 14px;
               border:1px solid rgba(99,102,241,.15); color:#4338ca; font-weight:700; }
.eq-table td { padding:8px 14px; border:1px solid #e2e8f0;
               font-family:'Fira Code',monospace; font-size:.79rem; color:#334155; }
.eq-table tr:nth-child(even) td { background:#f8fafc; }

.out-box { background:#f6f8fa; border:1px solid #d0d7de;
           border-radius:10px; padding:16px 18px;
           font-family:'Fira Code',monospace; font-size:.83rem;
           white-space:pre-wrap; color:#24292f; max-height:420px; overflow:auto;
           line-height:1.6; }
.err-box { background:rgba(239,68,68,.05); border:1px solid rgba(239,68,68,.25);
           border-radius:10px; padding:12px 16px;
           font-family:'Fira Code',monospace; font-size:.8rem;
           color:#b91c1c; white-space:pre-wrap; }
.sug-box { background:rgba(251,191,36,.07); border:1px solid rgba(251,191,36,.25);
           border-radius:10px; padding:12px 16px; color:#78350f;
           font-size:.85rem; margin-top:8px; line-height:1.6; }

.badge { display:inline-block; padding:3px 10px; border-radius:100px;
         font-size:.7rem; font-weight:700; }
.badge-blue   { background:#dbeafe; color:#1d4ed8; border:1px solid #bfdbfe; }
.badge-green  { background:#dcfce7; color:#15803d; border:1px solid #bbf7d0; }
.badge-amber  { background:#fef3c7; color:#b45309; border:1px solid #fde68a; }
.badge-red    { background:#fee2e2; color:#b91c1c; border:1px solid #fecaca; }
.badge-purple { background:#ede9fe; color:#6d28d9; border:1px solid #ddd6fe; }

.prog-bar  { height:5px; border-radius:3px; background:#e2e8f0; margin:4px 0 10px; }
.prog-fill { height:100%; border-radius:3px; background:linear-gradient(90deg,#4f46e5,#7c3aed); }

#MainMenu, footer { visibility:hidden; }
</style>
"""

# Shared CSS (identical in both themes)
CSS = _DARK  # legacy alias — pages that import CSS directly get dark


def get_theme() -> str:
    """Return 'Dark' or 'Light' from session state."""
    return st.session_state.get("_theme", "Dark")


def apply_css():
    """Inject theme CSS + render sidebar theme toggle."""
    # Sidebar toggle — must be inside 'with st.sidebar' to work on all pages
    with st.sidebar:
        st.markdown(
            "<p style='font-size:.7rem;text-transform:uppercase;letter-spacing:1px;"
            "color:#6b7280;margin:0 0 4px'>Theme</p>",
            unsafe_allow_html=True,
        )
        theme_choice = st.radio(
            "",
            ["🌙 Dark", "☀️ Light"],
            horizontal=True,
            key="_theme_radio",
            index=0 if st.session_state.get("_theme", "Dark") == "Dark" else 1,
            label_visibility="collapsed",
        )
        st.session_state["_theme"] = "Dark" if "Dark" in theme_choice else "Light"
        st.markdown("---")

    css = _DARK if st.session_state["_theme"] == "Dark" else _LIGHT
    st.markdown(css, unsafe_allow_html=True)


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
        'joined':  pd.to_datetime(['2019-03','2021-06','2017-01','2022-07','2020-11',
                                   '2018-04','2014-08','2020-09','2021-02','2018-03']),
    })
    dept = pd.DataFrame({
        'dept_name':['Engineering','HR','Sales','Finance'],
        'budget':   [500000,150000,300000,250000],
        'head_id':  [1,2,6,8],
        'location': ['NYC','LA','NYC','NYC'],
    })
    sales = pd.DataFrame({
        'sale_id': range(1,13),
        'product': ['Laptop','Phone','Tablet','Laptop','Phone','Headphones',
                    'Tablet','Laptop','Phone','Headphones','Monitor','Keyboard'],
        'region':  ['North','South','East','West','North','South',
                    'East','West','North','South','East','West'],
        'seller':  ['Alice','Bob','Charlie','Diana','Eve','Frank',
                    'Grace','Henry','Alice','Bob','Charlie','Diana'],
        'amount':  [1200,800,600,1350,750,200,580,1400,820,180,950,120],
        'qty':     [1,2,1,1,3,2,1,2,1,4,1,3],
        'date':    pd.to_datetime(['2024-01-15','2024-01-22','2024-02-05','2024-02-18',
                                   '2024-03-01','2024-03-14','2024-04-02','2024-04-20',
                                   '2024-05-08','2024-05-25','2024-06-10','2024-06-28']),
    })
    return emp, dept, sales


# ─── CODE EXECUTOR ────────────────────────────────────────────────────────────
_BLOCKED = ['os.remove','os.rmdir','shutil.rmtree','subprocess.Popen',
            '__import__("subprocess")', 'sys.exit']

def run_code(code: str, extra: dict = None):
    """Execute Python code locally; return (success, stdout, dataframes, error_text)."""
    for b in _BLOCKED:
        if b in code:
            return False, "", {}, f"🚫 Blocked operation: `{b}`"

    emp, dept, sales = get_data()
    stdout_buf = io.StringIO()
    result_dfs = {}
    printed_items = []

    def _print(*args, sep=' ', end='\n', **kw):
        parts = []
        for a in args:
            if isinstance(a, pd.DataFrame):
                result_dfs[f'_printed_{len(result_dfs)}'] = a
                parts.append(f'[DataFrame shown below ↓]')
            elif isinstance(a, pd.Series):
                result_dfs[f'_series_{len(result_dfs)}'] = a.to_frame()
                parts.append(f'[Series shown below ↓]')
            else:
                parts.append(str(a))
        line = sep.join(parts) + end
        stdout_buf.write(line)

    globs = {
        'pd': pd, 'np': np, 'print': _print,
        'emp': emp.copy(), 'dept': dept.copy(), 'sales': sales.copy(),
    }
    if extra:
        globs.update(extra)

    try:
        # Add pyspark if available
        try:
            from pyspark.sql import SparkSession
            globs['SparkSession'] = SparkSession
        except ImportError:
            pass
        exec(compile(code, '<playground>', 'exec'), globs)
        # collect named DataFrames
        for k, v in globs.items():
            if isinstance(v, pd.DataFrame) and k not in ('pd','np','emp','dept','sales','__builtins__'):
                result_dfs[k] = v
        return True, stdout_buf.getvalue(), result_dfs, None
    except Exception:
        return False, stdout_buf.getvalue(), {}, traceback.format_exc(limit=6)


# ─── SQL EXECUTOR (DuckDB) ────────────────────────────────────────────────────
def sql_run(query: str):
    emp, dept, sales = get_data()
    try:
        import duckdb
        con = duckdb.connect(':memory:')
        con.register('emp', emp)
        con.register('dept', dept)
        con.register('sales', sales)
        df = con.execute(query).df()
        return True, df, None
    except ImportError:
        return False, None, "DuckDB not installed. Run: pip install duckdb"
    except Exception as e:
        return False, None, str(e)


# ─── ERROR SUGGESTIONS ────────────────────────────────────────────────────────
ERROR_MAP = [
    # (pattern, suggestion_list)
    (r'SyntaxError',      ["Check for missing `:` after `if/for/while/def/class`",
                           "Look for unclosed `()`, `[]`, `{}` or quotes `\"` `'`",
                           "Ensure proper indentation — Python uses 4 spaces"]),
    (r'IndentationError', ["Use 4 spaces (not tabs) for indentation",
                           "Don't mix tabs and spaces in the same file",
                           "Every block after `:` must be indented"]),
    (r'NameError: name \'(\\w+)\' is not defined',
                          ["Variable may not be assigned yet — check spelling",
                           "Did you forget to import the module?",
                           "Variables are case-sensitive: `df` ≠ `DF`"]),
    (r'AttributeError',   ["Check if the method/attribute name is correct",
                           "Use `dir(obj)` to see available attributes",
                           "Pandas: use `df['col']` not `df.col` for column names with spaces"]),
    (r'KeyError',         ["The key doesn't exist — use `dict.keys()` or `df.columns` to check",
                           "Use `df.get(key, default)` or `dict.get(key, default)` for safe access",
                           "Check for typos or extra spaces in the key name"]),
    (r'IndexError',       ["List index out of range — valid range is 0 to len(list)-1",
                           "Use `len(list)` to check the list size before indexing",
                           "Negative indices work in Python: list[-1] is the last element"]),
    (r'TypeError',        ["Incompatible types — e.g. adding str + int won't work",
                           "Use `str()`, `int()`, `float()` to convert types",
                           "Check function signature — you may have passed wrong argument types"]),
    (r'ValueError',       ["The value has the right type but is invalid for the operation",
                           "Common: `int('abc')` — can't convert non-numeric string to int",
                           "In pandas: check if the column contains the expected data type"]),
    (r'ImportError|ModuleNotFoundError',
                          ["Install the module: `pip install <module_name>`",
                           "Check the module name spelling",
                           "Virtual environment might not have the module — check `pip list`"]),
    (r'FileNotFoundError',["Check if the file path is correct — use raw strings `r'path'` on Windows",
                           "Use `os.path.exists(path)` to verify the path before opening",
                           "Current working directory might not be what you expect — check `os.getcwd()`"]),
    (r'ZeroDivisionError',["You're dividing by zero — add a check: `if denominator != 0`",
                           "Use `try/except ZeroDivisionError` to handle it"]),
    (r'RecursionError',   ["Function is calling itself too many times",
                           "Check your base case in recursive functions",
                           "Increase limit with `sys.setrecursionlimit(n)` if intentional"]),
    (r'MemoryError',      ["Dataset too large for available RAM",
                           "Use `df.dtypes` to downcast types — e.g. int64 → int32",
                           "Process data in chunks: `pd.read_csv(file, chunksize=10000)`"]),
    (r'PermissionError',  ["No permission to read/write the file",
                           "Check file is not open in another application",
                           "Try running with elevated permissions or change file permissions"]),
    (r"'DataFrame' object has no attribute",
                          ["Pandas method name may be wrong — check the docs",
                           "pandas.DataFrame API: head(), tail(), info(), describe(), groupby(), etc.",
                           "Use `df.columns` to verify column names first"]),
    (r'column.*does not exist|KeyError.*DataFrame',
                          ["Column doesn't exist — check `df.columns`",
                           "Column names are case-sensitive",
                           "Use `df.rename(columns={'old':'new'})` to fix column names"]),
]

def get_suggestions(error_text: str) -> list:
    sug = []
    for pattern, suggestions in ERROR_MAP:
        if re.search(pattern, error_text, re.IGNORECASE):
            sug.extend(suggestions)
    return sug[:5]  # max 5 suggestions


# ─── RENDER HELPERS ───────────────────────────────────────────────────────────
def apply_css():
    st.markdown(CSS, unsafe_allow_html=True)

def callout(text: str, kind: str = 'note'):
    st.markdown(f'<div class="{kind}">{text}</div>', unsafe_allow_html=True)

def section(title: str, icon: str = ''):
    st.markdown(f'<div class="sec-hdr">{icon} {title}</div>', unsafe_allow_html=True)

def render_run_result(success, stdout, dfs, err):
    if stdout and stdout.strip():
        st.markdown('<div class="out-box">' + stdout.replace('<','&lt;') + '</div>', unsafe_allow_html=True)
    for name, df in dfs.items():
        lbl = name if not name.startswith('_') else 'DataFrame output'
        st.caption(f"📊 {lbl}")
        st.dataframe(df, use_container_width=True)
    if err:
        st.markdown(f'<div class="err-box">❌ {err}</div>', unsafe_allow_html=True)
        sug = get_suggestions(err)
        if sug:
            sug_html = "".join(f"<div>💡 {s}</div>" for s in sug)
            st.markdown(f'<div class="sug-box"><b>Suggestions:</b><br>{sug_html}</div>',
                        unsafe_allow_html=True)
    elif not stdout and not dfs:
        st.info("Code ran successfully with no output. Add `print()` to see results.", icon="✅")

def inline_run(code_default: str, key: str, height: int = 200):
    """Mini editor + run button embedded in notes pages."""
    code = st.text_area("✏️ Edit & run:", value=code_default.strip(),
                        height=height, key=key,
                        label_visibility="collapsed")
    if st.button("▶ Run", key=f"run_{key}"):
        ok, out, dfs, err = run_code(code)
        render_run_result(ok, out, dfs, err)
