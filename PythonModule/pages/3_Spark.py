"""PySpark notes — SparkSession, DataFrames, SQL, Window functions, I/O."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from utils import apply_css, callout, inline_run, run_code

import streamlit as st

st.set_page_config(page_title="Spark Notes — PyDE", page_icon="⚡", layout="wide")
apply_css()

st.markdown('<div class="hero"><h1>⚡ PySpark — Complete Notes</h1>'
            '<p>SparkSession · RDDs · DataFrames · SparkSQL · Window Functions · Read/Write · Optimization</p></div>',
            unsafe_allow_html=True)

TOPICS = [
    "Overview & Architecture","SparkSession Setup","RDDs","DataFrames — Create & Schema",
    "Transformations & Actions","Column Operations & Functions","Filtering & Selection",
    "GroupBy & Aggregation","Joins","Window Functions",
    "Spark SQL","Reading Data","Writing Data","Performance & Optimization",
    "Pandas ↔ PySpark Comparison"
]

with st.sidebar:
    st.markdown("### ⚡ PySpark Topics")
    topic = st.radio("", TOPICS, label_visibility="collapsed")

# Check PySpark availability
try:
    import pyspark
    SPARK_OK = True
    SPARK_VER = pyspark.__version__
except ImportError:
    SPARK_OK = False
    SPARK_VER = None

if SPARK_OK:
    st.success(f"✅ PySpark {SPARK_VER} detected — code blocks are runnable!", icon="⚡")
else:
    callout("⚠️ PySpark not installed. Install it: <code>pip install pyspark</code><br>"
            "All code blocks below show <b>real PySpark code with expected output</b>.", "warn")

st.markdown(f"## {topic}")

# ── Helper to show code + expected output ──────────────────────────────────
def spark_block(code: str, expected_output: str, key: str, height=220):
    col1, col2 = st.columns([3,2])
    with col1:
        st.markdown("**Code:**")
        if SPARK_OK:
            user_code = st.text_area("", value=code.strip(), height=height, key=key)
            if st.button("▶ Run", key=f"run_{key}"):
                ok, out, dfs, err = run_code(user_code)
                if err:
                    st.markdown(f'<div class="err-box">❌ {err}</div>', unsafe_allow_html=True)
                else:
                    if out:
                        st.markdown(f'<div class="out-box">{out}</div>', unsafe_allow_html=True)
        else:
            st.code(code.strip(), language="python")
    with col2:
        st.markdown("**Expected Output:**")
        st.markdown(f'<div class="out-box" style="color:#3fb950">{expected_output}</div>',
                    unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
if topic == "Overview & Architecture":
    st.markdown("""
## What is Apache Spark?

Apache Spark is a **unified analytics engine** for large-scale data processing.

| Feature | Description |
|---------|-------------|
| **Speed** | 100× faster than Hadoop MapReduce (in-memory computation) |
| **Versatility** | Batch, streaming, ML, graph — one engine |
| **Language** | Python (PySpark), Scala, Java, R, SQL |
| **Fault Tolerance** | RDD lineage, automatic recovery |
| **Lazy Evaluation** | Transformations build a DAG; actions trigger execution |

### Spark Architecture
```
Driver Program (your code)
    │
    ├── SparkContext / SparkSession
    │
    └── Cluster Manager (YARN / Mesos / Kubernetes / Standalone)
            │
            ├── Executor (Node 1)  → Tasks → Cache
            ├── Executor (Node 2)  → Tasks → Cache
            └── Executor (Node 3)  → Tasks → Cache
```

### Key Concepts
| Term | Meaning |
|------|---------|
| **RDD** | Resilient Distributed Dataset — low-level, immutable |
| **DataFrame** | RDD + schema — high-level, SQL-like |
| **Dataset** | Typed DataFrame (Scala/Java only) |
| **Transformation** | Lazy operation — returns new RDD/DF |
| **Action** | Triggers execution — returns result to driver |
| **Partition** | Unit of parallelism |
| **Stage** | Set of tasks without shuffle |
| **Job** | One Action = one Job |
| **DAG** | Directed Acyclic Graph of operations |
""")
    callout("<b>Key Rule:</b> Transformations are LAZY (nothing runs). Actions are EAGER (job executes).", "tip")

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "SparkSession Setup":
    spark_block("""
from pyspark.sql import SparkSession
from pyspark import SparkConf

# ── Basic SparkSession ────────────────────────────────────────────
spark = SparkSession.builder \\
    .appName("PyDE Demo") \\
    .master("local[*]") \\
    .config("spark.sql.shuffle.partitions", "4") \\
    .getOrCreate()

print(spark)
print("Spark version:", spark.version)
print("Partitions:", spark.sparkContext.defaultParallelism)

# ── SparkContext ───────────────────────────────────────────────────
sc = spark.sparkContext
print("App name:", sc.appName)
print("UI port:", sc.uiWebUrl)

# ── Configuration ─────────────────────────────────────────────────
spark.conf.set("spark.sql.legacy.timeParserPolicy", "LEGACY")
# Access all configs
conf_df = spark.sparkContext.getConf().getAll()
print("Sample config:", conf_df[:3])

spark.stop()
""",
"""SparkSession[master=local[*], appName=PyDE Demo]
Spark version: 3.5.0
Partitions: 8
App name: PyDE Demo
...""", key="ss1")

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "RDDs":
    spark_block("""
from pyspark.sql import SparkSession
spark = SparkSession.builder.master("local[*]").appName("RDD").getOrCreate()
sc = spark.sparkContext

# ── Create RDD ────────────────────────────────────────────────────
rdd = sc.parallelize([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
print("Partitions:", rdd.getNumPartitions())

# ── Transformations (lazy) ────────────────────────────────────────
evens   = rdd.filter(lambda x: x % 2 == 0)
doubled = rdd.map(lambda x: x * 2)
squared = rdd.map(lambda x: (x, x**2))

# ── Actions (eager) ───────────────────────────────────────────────
print("Evens:  ", evens.collect())
print("Doubled:", doubled.collect())
print("Sum:    ", rdd.sum())
print("Count:  ", rdd.count())
print("First:  ", rdd.first())
print("Take 3: ", rdd.take(3))
print("Top  3: ", rdd.top(3))

# ── Word count example ────────────────────────────────────────────
text = sc.parallelize(["data engineer python spark",
                        "spark python data",
                        "engineer spark pandas"])
counts = (text
    .flatMap(lambda line: line.split())   # split into words
    .map(lambda word: (word, 1))          # (word, 1) pairs
    .reduceByKey(lambda a, b: a + b)      # sum counts
    .sortBy(lambda x: -x[1])             # sort by count desc
)
print("Word counts:", counts.collect())

# ── Key-Value RDD ─────────────────────────────────────────────────
dept_sal = sc.parallelize([('Eng',95000),('HR',65000),('Eng',88000),
                            ('Sales',72000),('HR',61000)])
by_dept = dept_sal.groupByKey().mapValues(list)
print("By dept:", by_dept.collect())

avg_by_dept = dept_sal.mapValues(lambda s: (s,1)) \\
    .reduceByKey(lambda a,b: (a[0]+b[0], a[1]+b[1])) \\
    .mapValues(lambda x: x[0]/x[1])
print("Avg by dept:", avg_by_dept.collect())
spark.stop()
""",
"""Partitions: 8
Evens:   [2, 4, 6, 8, 10]
Doubled: [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]
Sum:     55
Count:   10
First:   1
Take 3:  [1, 2, 3]
Top  3:  [10, 9, 8]
Word counts: [('spark', 3), ('data', 2), ('engineer', 2), ('python', 2), ('pandas', 1)]
By dept: [('Eng',[95000,88000]), ('HR',[65000,61000]), ('Sales',[72000])]
Avg by dept: [('Eng',91500.0), ('HR',63000.0), ('Sales',72000.0)]""", key="rdd1", height=340)

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "DataFrames — Create & Schema":
    spark_block("""
from pyspark.sql import SparkSession
from pyspark.sql.types import *
import pyspark.sql.functions as F

spark = SparkSession.builder.master("local[*]").appName("DF").getOrCreate()

# ── From list of tuples + schema ─────────────────────────────────
schema = StructType([
    StructField("name",   StringType(),  False),
    StructField("dept",   StringType(),  True),
    StructField("salary", IntegerType(), True),
    StructField("years",  IntegerType(), True),
])
data = [("Alice","Engineering",95000,5),("Bob","HR",65000,3),
        ("Charlie","Engineering",88000,7),("Diana","Sales",72000,2)]

df = spark.createDataFrame(data, schema)
df.show()
df.printSchema()
print("Rows:", df.count(), "Cols:", len(df.columns))

# ── From dict (via pandas) ─────────────────────────────────────────
import pandas as pd
pdf = pd.DataFrame({'a':[1,2,3],'b':['x','y','z']})
sdf = spark.createDataFrame(pdf)
sdf.show()

# ── Basic info ────────────────────────────────────────────────────
print("Columns:", df.columns)
print("dtypes:", df.dtypes)
df.describe().show()

# ── toDF — rename all columns ─────────────────────────────────────
df2 = df.toDF("employee","department","annual_salary","tenure")
df2.show(2)

spark.stop()
""",
"""+-------+-----------+------+-----+
|   name|       dept|salary|years|
+-------+-----------+------+-----+
|  Alice|Engineering| 95000|    5|
|    Bob|         HR| 65000|    3|
|Charlie|Engineering| 88000|    7|
|  Diana|      Sales| 72000|    2|
+-------+-----------+------+-----+
root
 |-- name: string (nullable = false)
 |-- dept: string (nullable = true)
 |-- salary: integer (nullable = true)
 |-- years: integer (nullable = true)
Rows: 4 Cols: 4""", key="df_create1", height=320)

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "Transformations & Actions":
    st.markdown("""
## Transformations vs Actions

| Type | Examples | Trigger execution? |
|------|----------|-------------------|
| **Narrow transformation** | `filter`, `map`, `select`, `withColumn` | ❌ Lazy |
| **Wide transformation** | `groupBy`, `join`, `sort`, `distinct` (causes shuffle) | ❌ Lazy |
| **Action** | `show`, `count`, `collect`, `save`, `first`, `take` | ✅ Yes |
""")
    spark_block("""
from pyspark.sql import SparkSession
import pyspark.sql.functions as F

spark = SparkSession.builder.master("local[*]").appName("TA").getOrCreate()
data = [("Alice","Eng",95000,5),("Bob","HR",65000,3),
        ("Charlie","Eng",88000,7),("Diana","Sales",72000,2),("Eve","HR",61000,4)]
df = spark.createDataFrame(data, ["name","dept","salary","years"])

# ── TRANSFORMATIONS (lazy — build DAG) ────────────────────────────
df2 = df.select("name","salary")         # narrow
df3 = df.filter(df.salary > 70000)       # narrow
df4 = df.groupBy("dept").agg(F.avg("salary").alias("avg_sal"))  # wide
df5 = df.withColumn("monthly", df.salary / 12)  # narrow

# ── ACTIONS (trigger execution) ───────────────────────────────────
df.show()                         # show up to 20 rows
df3.show()                        # filtered
print("Count:", df.count())       # exact count
print("First:", df.first())       # first Row
print("Take 2:", df.take(2))      # list of Row
print("Collect:", df.collect())   # all rows — careful on big data!
print("Head 3:", df.head(3))      # same as take(3)
df4.show()
df5.show()

spark.stop()
""",
"""+-------+----+------+-----+
|   name|dept|salary|years|
+-------+----+------+-----+
|  Alice| Eng| 95000|    5|
|    Bob|  HR| 65000|    3|
...
+-------+----+------+-----+
Count: 5
First: Row(name='Alice', dept='Eng', salary=95000, years=5)
...""", key="ta1", height=280)

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "Column Operations & Functions":
    spark_block("""
from pyspark.sql import SparkSession
import pyspark.sql.functions as F
from pyspark.sql.functions import col, lit, when, coalesce, concat, regexp_extract

spark = SparkSession.builder.master("local[*]").appName("cols").getOrCreate()
data = [("Alice","Eng",95000,5,"NYC"),("Bob","HR",65000,3,"LA"),
        ("Charlie","Eng",88000,7,"NYC"),("Diana","Sales",72000,2,"Chicago")]
df = spark.createDataFrame(data, ["name","dept","salary","years","city"])

# ── withColumn — add or replace ───────────────────────────────────
df = df.withColumn("monthly",    df.salary / 12) \\
       .withColumn("annual_bonus", df.salary * 0.1) \\
       .withColumn("senior",     df.salary >= 90000) \\
       .withColumn("name_upper", F.upper(col("name"))) \\
       .withColumn("dept_len",   F.length(col("dept")))
df.show()

# ── when / otherwise (CASE WHEN) ─────────────────────────────────
df = df.withColumn("level",
    when(col("salary") >= 90000, "Senior")
    .when(col("salary") >= 70000, "Mid")
    .otherwise("Junior")
)
df.select("name","salary","level").show()

# ── String functions ──────────────────────────────────────────────
df.withColumn("dept_lower", F.lower("dept")) \\
  .withColumn("initial",    F.substring("name",1,1)) \\
  .withColumn("email",      F.concat(F.lower("name"), lit("@co.com"))) \\
  .select("name","initial","dept_lower","email").show()

# ── Math functions ────────────────────────────────────────────────
df.select("salary",
    F.round("salary",-3).alias("rounded_k"),
    F.log(col("salary")).alias("log_sal"),
    F.sqrt("salary").alias("sqrt_sal"),
).show(3)

spark.stop()
""",
"""+-------+----+------+-----+----+-------+-----------+--------+--------+
|   name|dept|salary|years|city|monthly|annual_bonus|  senior|name_upper|
+-------+----+------+-----+----+-------+-----------+--------+----------+
|  Alice| Eng| 95000|    5| NYC|7916.67|     9500.0|    true|     ALICE|
...
name:Alice salary:95000 level:Senior
...""", key="col1", height=340)

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "Filtering & Selection":
    spark_block("""
from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder.master("local[*]").appName("filter").getOrCreate()
data = [("Alice","Eng",95000,5,"NYC"),("Bob","HR",65000,3,"LA"),
        ("Charlie","Eng",88000,7,"NYC"),("Diana","Sales",72000,2,"Chicago"),
        ("Eve","HR",61000,4,"LA"),("Frank","Sales",78000,6,"NYC")]
df = spark.createDataFrame(data, ["name","dept","salary","years","city"])

# ── select ────────────────────────────────────────────────────────
df.select("name","dept","salary").show(3)
df.select(col("name"), col("salary") * 1.1).show(3)  # expression in select

# ── filter / where (identical) ───────────────────────────────────
df.filter(col("salary") > 80000).show()
df.where("dept = 'Engineering'").show()  # SQL string syntax

# ── Multiple conditions ───────────────────────────────────────────
df.filter((col("dept") == "Eng") & (col("salary") > 85000)).show()
df.filter((col("city") == "NYC") | (col("city") == "LA")).show()
df.filter(~(col("dept") == "HR")).show()  # NOT

# ── isin ──────────────────────────────────────────────────────────
df.filter(col("dept").isin("Eng","Finance")).show()

# ── between ───────────────────────────────────────────────────────
df.filter(col("salary").between(65000, 90000)).show()

# ── isNull / isNotNull ────────────────────────────────────────────
df.filter(col("city").isNull()).show()
df.filter(col("city").isNotNull()).show()

# ── like / startswith ─────────────────────────────────────────────
df.filter(col("name").like("A%")).show()
df.filter(col("city").startswith("N")).show()

# ── drop columns ─────────────────────────────────────────────────
df.drop("city","years").show(2)

# ── distinct ─────────────────────────────────────────────────────
print("Unique depts:", df.select("dept").distinct().count())
df.select("dept","city").distinct().show()
spark.stop()
""",
"""+-------+----+------+
|   name|dept|salary|
+-------+----+------+
|  Alice| Eng| 95000|
|    Bob|  HR| 65000|
|Charlie| Eng| 88000|
+-------+----+------+
...(filtered results)...""", key="flt2", height=320)

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "GroupBy & Aggregation":
    spark_block("""
from pyspark.sql import SparkSession
import pyspark.sql.functions as F

spark = SparkSession.builder.master("local[*]").appName("grp").getOrCreate()
data = [("Alice","Eng",95000,5),("Bob","HR",65000,3),("Charlie","Eng",88000,7),
        ("Diana","Sales",72000,2),("Eve","HR",61000,4),("Frank","Sales",78000,6),
        ("Grace","Eng",105000,10),("Henry","Finance",82000,4)]
df = spark.createDataFrame(data, ["name","dept","salary","years"])

# ── groupBy + single agg ──────────────────────────────────────────
df.groupBy("dept").avg("salary").show()

# ── Multiple aggregations ─────────────────────────────────────────
df.groupBy("dept").agg(
    F.count("name").alias("headcount"),
    F.avg("salary").alias("avg_salary"),
    F.max("salary").alias("max_salary"),
    F.min("salary").alias("min_salary"),
    F.sum("salary").alias("total_payroll"),
    F.stddev("salary").alias("stddev_sal"),
    F.avg("years").alias("avg_years"),
).orderBy("avg_salary", ascending=False).show()

# ── Collect list / set ───────────────────────────────────────────
df.groupBy("dept").agg(
    F.collect_list("name").alias("members"),
    F.count("name").alias("count")
).show(truncate=False)

# ── rollup and cube ────────────────────────────────────────────────
df.rollup("dept").agg(F.avg("salary").alias("avg")).show()
df.cube("dept").agg(F.count("*").alias("cnt")).orderBy("dept").show()

# ── countDistinct ─────────────────────────────────────────────────
print("Distinct depts:", df.select(F.countDistinct("dept")).collect()[0][0])

spark.stop()
""",
"""+-------+---------+
|   dept|avg(salary)|
+-------+---------+
|Eng    | 96000.0 |
|Finance| 82000.0 |
|Sales  | 75000.0 |
|HR     | 63000.0 |
+-------+---------+
...""", key="grp2", height=340)

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "Joins":
    spark_block("""
from pyspark.sql import SparkSession

spark = SparkSession.builder.master("local[*]").appName("join").getOrCreate()
emp_data = [("Alice","Engineering",95000),("Bob","HR",65000),
            ("Charlie","Engineering",88000),("Diana","Sales",72000)]
dept_data = [("Engineering",500000),("HR",150000),("Finance",250000)]

emp  = spark.createDataFrame(emp_data,  ["name","dept","salary"])
dept = spark.createDataFrame(dept_data, ["dept_name","budget"])

# ── INNER JOIN ────────────────────────────────────────────────────
inner = emp.join(dept, emp.dept == dept.dept_name, "inner")
inner.select("name","dept","salary","budget").show()

# ── LEFT JOIN ─────────────────────────────────────────────────────
left = emp.join(dept, emp.dept == dept.dept_name, "left")
left.select("name","dept","salary","budget").show()  # Diana has null budget

# ── RIGHT JOIN ────────────────────────────────────────────────────
right = emp.join(dept, emp.dept == dept.dept_name, "right")
right.select("name","dept_name","budget").show()  # Finance has null name

# ── FULL OUTER JOIN ───────────────────────────────────────────────
full = emp.join(dept, emp.dept == dept.dept_name, "outer")
full.show()

# ── Cross join ────────────────────────────────────────────────────
cross = emp.crossJoin(dept)
print("Cross join rows:", cross.count())  # 4 * 3 = 12

# ── Self join ─────────────────────────────────────────────────────
e1 = emp.alias("e1"); e2 = emp.alias("e2")
# Employees in the same dept
same_dept = e1.join(e2, (e1.dept == e2.dept) & (e1.name != e2.name))
same_dept.select("e1.name","e1.dept","e2.name").show()

spark.stop()
""",
"""+-------+-----------+------+------+
|   name|       dept|salary|budget|
+-------+-----------+------+------+
|  Alice|Engineering| 95000|500000|
|Charlie|Engineering| 88000|500000|
|    Bob|         HR| 65000|150000|
+-------+-----------+------+------+
(LEFT JOIN keeps Diana with null budget)
Cross join rows: 12""", key="join1", height=320)

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "Window Functions":
    spark_block("""
from pyspark.sql import SparkSession
from pyspark.sql import Window
import pyspark.sql.functions as F

spark = SparkSession.builder.master("local[*]").appName("win").getOrCreate()
data = [("Alice","Eng",95000,5),("Bob","HR",65000,3),("Charlie","Eng",88000,7),
        ("Diana","Sales",72000,2),("Eve","HR",61000,4),("Frank","Sales",78000,6),
        ("Grace","Eng",105000,10),("Henry","Finance",82000,4)]
df = spark.createDataFrame(data, ["name","dept","salary","years"])

# ── Window spec ────────────────────────────────────────────────────
win_dept = Window.partitionBy("dept").orderBy(F.desc("salary"))
win_all  = Window.orderBy(F.desc("salary"))

# ── Ranking functions ──────────────────────────────────────────────
df2 = df \\
    .withColumn("row_number",  F.row_number().over(win_dept)) \\
    .withColumn("rank",        F.rank().over(win_dept)) \\
    .withColumn("dense_rank",  F.dense_rank().over(win_dept)) \\
    .withColumn("global_rank", F.rank().over(win_all))

df2.select("name","dept","salary","row_number","rank","dense_rank","global_rank") \\
   .orderBy("dept","row_number").show()

# ── LAG / LEAD ────────────────────────────────────────────────────
win_dept_years = Window.partitionBy("dept").orderBy("years")
df3 = df \\
    .withColumn("prev_sal",  F.lag("salary",1).over(win_dept_years)) \\
    .withColumn("next_sal",  F.lead("salary",1).over(win_dept_years)) \\
    .withColumn("sal_diff",  F.col("salary") - F.lag("salary",1).over(win_dept_years))

df3.select("name","dept","years","salary","prev_sal","next_sal","sal_diff") \\
   .orderBy("dept","years").show()

# ── Running totals / cumulative ─────────────────────────────────
win_cum = Window.partitionBy("dept").orderBy("salary").rowsBetween(
    Window.unboundedPreceding, Window.currentRow
)
df4 = df.withColumn("running_total", F.sum("salary").over(win_cum)) \\
        .withColumn("running_avg",   F.avg("salary").over(win_cum))
df4.select("dept","name","salary","running_total","running_avg").show()

spark.stop()
""",
"""+------+---+------+----------+----+----------+-----------+
|  name|dept|salary|row_number|rank|dense_rank|global_rank|
+------+---+------+----------+----+----------+-----------+
| Grace| Eng|105000|         1|   1|         1|          1|
| Alice| Eng| 95000|         2|   2|         2|          2|
|Charlie|Eng| 88000|         3|   3|         3|          4|
|  Bob |  HR| 65000|         1|   1|         1|          6|
|  Eve |  HR| 61000|         2|   2|         2|          7|
...
lag/lead shows previous and next salaries within dept""", key="win2", height=360)

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "Spark SQL":
    spark_block(r"""
from pyspark.sql import SparkSession
import pyspark.sql.functions as F

spark = SparkSession.builder.master("local[*]").appName("sql").getOrCreate()
data = [("Alice","Engineering",95000,5,"NYC"),("Bob","HR",65000,3,"LA"),
        ("Charlie","Engineering",88000,7,"NYC"),("Diana","Sales",72000,2,"Chicago"),
        ("Eve","HR",61000,4,"LA"),("Frank","Sales",78000,6,"NYC"),
        ("Grace","Engineering",105000,10,"Chicago")]
df = spark.createDataFrame(data, ["name","dept","salary","years","city"])

# Register temp view
df.createOrReplaceTempView("employees")

# Basic SELECT
spark.sql("SELECT * FROM employees").show()

# WHERE + ORDER BY
spark.sql(
    "SELECT name, dept, salary FROM employees WHERE salary > 75000 ORDER BY salary DESC"
).show()

# GROUP BY + HAVING
spark.sql(
    "SELECT dept, COUNT(*) AS headcount, ROUND(AVG(salary),0) AS avg_salary "
    "FROM employees GROUP BY dept HAVING AVG(salary) > 70000 ORDER BY avg_salary DESC"
).show()

# CASE WHEN
spark.sql(
    "SELECT name, salary, "
    "CASE WHEN salary>=90000 THEN 'Senior' WHEN salary>=70000 THEN 'Mid' ELSE 'Junior' END AS level "
    "FROM employees WHERE city IN ('NYC','Chicago')"
).show()

# CTE (WITH clause)
spark.sql(
    "WITH dept_avg AS (SELECT dept, AVG(salary) AS avg_sal FROM employees GROUP BY dept) "
    "SELECT e.name, e.dept, e.salary, d.avg_sal, ROUND(e.salary/d.avg_sal*100,1) AS pct_of_avg "
    "FROM employees e JOIN dept_avg d ON e.dept = d.dept ORDER BY pct_of_avg DESC"
).show()

spark.stop()
""",
"""(Full employee table)
+-------+-----------+------+
|   name|       dept|salary|
+-------+-----------+------+
|  Grace|Engineering|105000|
|  Alice|Engineering| 95000|
...
Dept summary with HAVING:
+-----------+---------+----------+---------+
|       dept|headcount|avg_salary|max_salary|
+-----------+---------+----------+---------+
|Engineering|        3|  96000.0 |  105000 |
|      Sales|        2|  75000.0 |   78000 |
+-----------+---------+----------+---------+""", key="sql2", height=420)

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "Reading Data":
    st.markdown("""
## Reading Data into Spark

All read operations return a **DataFrame**.

```python
from pyspark.sql import SparkSession
from pyspark.sql.types import StructType, StructField, StringType, IntegerType

spark = SparkSession.builder.master("local[*]").getOrCreate()
```
""")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### 📄 CSV")
        st.code("""
# Basic
df = spark.read.csv("data.csv", header=True, inferSchema=True)

# With schema (no inference — faster & safer)
schema = StructType([
    StructField("name",   StringType(),  True),
    StructField("salary", IntegerType(), True),
])
df = spark.read.csv("data.csv", header=True, schema=schema)

# Options
df = spark.read \\
    .option("delimiter", ";") \\
    .option("quote", '"') \\
    .option("nullValue", "N/A") \\
    .option("dateFormat", "yyyy-MM-dd") \\
    .csv("data.csv", header=True)
""", language="python")

        st.markdown("### 🗄️ Parquet")
        st.code("""
# Read Parquet (columnar — preferred for Spark)
df = spark.read.parquet("data.parquet")

# Partition-aware (reads only matching partitions)
df = spark.read.parquet("data/")  # partitioned by e.g. year/month

# Specify columns (projection pushdown)
df = spark.read \\
    .option("mergeSchema", "true") \\
    .parquet("data/*.parquet")
""", language="python")

    with col2:
        st.markdown("### 📋 JSON")
        st.code("""
# Single-line JSON (default)
df = spark.read.json("data.json")

# Multi-line JSON (each file = one record)
df = spark.read \\
    .option("multiline", "true") \\
    .json("data.json")

# Nested JSON is automatically inferred
# Access nested: df.select("user.name")
""", language="python")

        st.markdown("### 🗃️ JDBC / Database")
        st.code("""
df = spark.read \\
    .format("jdbc") \\
    .option("url", "jdbc:postgresql://host:5432/db") \\
    .option("dbtable", "employees") \\
    .option("user", "admin") \\
    .option("password", "pass") \\
    .option("driver", "org.postgresql.Driver") \\
    .option("numPartitions", 10) \\
    .option("partitionColumn", "emp_id") \\
    .option("lowerBound", 1) \\
    .option("upperBound", 1000) \\
    .load()

# Read with query
df = spark.read \\
    .format("jdbc") \\
    .option("dbtable", "(SELECT * FROM emp WHERE dept='Eng') t") \\
    .load()
""", language="python")

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "Writing Data":
    st.markdown("## Writing DataFrames")
    st.code("""
from pyspark.sql import SparkSession
spark = SparkSession.builder.master("local[*]").getOrCreate()

# ── CSV ───────────────────────────────────────────────────────────
df.write \\
    .mode("overwrite")         # overwrite, append, ignore, errorIfExists
    .option("header", "true") \\
    .option("delimiter", ",") \\
    .csv("output/employees/")

# ── Parquet (recommended for production) ──────────────────────────
df.write \\
    .mode("overwrite") \\
    .partitionBy("dept", "year") \\   # partitioned storage
    .parquet("output/employees_parquet/")

# ── JSON ──────────────────────────────────────────────────────────
df.write.mode("append").json("output/employees_json/")

# ── ORC ───────────────────────────────────────────────────────────
df.write.orc("output/employees_orc/")

# ── Delta Lake (requires delta-spark) ────────────────────────────
df.write \\
    .format("delta") \\
    .mode("overwrite") \\
    .save("output/delta/employees/")

# ── JDBC ──────────────────────────────────────────────────────────
df.write \\
    .format("jdbc") \\
    .option("url", "jdbc:postgresql://host:5432/db") \\
    .option("dbtable", "employees") \\
    .option("user", "admin") \\
    .option("password", "pass") \\
    .mode("append") \\
    .save()

# ── Single file output (coalesce) ────────────────────────────────
df.coalesce(1).write.csv("output/single_file/")

# ── Control output partitions ─────────────────────────────────────
df.repartition(10).write.parquet("output/")  # 10 parquet files
""", language="python")

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "Performance & Optimization":
    st.markdown("""
## Spark Performance Optimization

### 1. Partitioning
""")
    st.code("""
# Check current partitions
print("Partitions:", df.rdd.getNumPartitions())

# Repartition — increase/decrease, triggers shuffle
df_repartitioned = df.repartition(20)
df_repartitioned = df.repartition(10, "dept")  # by column

# Coalesce — decrease only, no shuffle (faster)
df_fewer = df.coalesce(4)

# Ideal: 128-256 MB per partition
# Too few = underutilized CPUs; too many = overhead
""", language="python")

    st.markdown("### 2. Caching & Persistence")
    st.code("""
from pyspark import StorageLevel

# Cache in memory (default)
df.cache()  # same as persist(MEMORY_AND_DISK)
df.count()  # trigger caching

# Persist with specific storage level
df.persist(StorageLevel.MEMORY_AND_DISK)
df.persist(StorageLevel.DISK_ONLY)
df.persist(StorageLevel.MEMORY_ONLY_SER)  # serialized — less memory

# Unpersist when done
df.unpersist()

# Check if cached
print(df.is_cached)
""", language="python")

    st.markdown("### 3. Broadcast Join (small table)")
    st.code("""
from pyspark.sql.functions import broadcast

# When one table is small (<10MB), broadcast it
large_df = spark.read.parquet("large_orders/")
small_df = spark.read.csv("lookup.csv", header=True)

# Broadcast the small table to all executors (no shuffle!)
result = large_df.join(broadcast(small_df), "product_id")
""", language="python")

    st.markdown("### 4. Pushdown & Predicate Optimization")
    st.code("""
# Read only needed columns (projection pushdown)
df = spark.read.parquet("data/").select("name","salary","dept")

# Filter early — pushdown to data source
df = spark.read.parquet("data/") \\
    .filter("dept = 'Engineering'")     # pushed to parquet reader

# Use partitioned columns in filter (partition pruning)
df = spark.read.parquet("data/year=2024/")  # only reads 2024

# Avoid UDFs when built-in functions work
# ❌ slow = df.withColumn("upper", udf(lambda x: x.upper())(col("name")))
# ✅ fast
from pyspark.sql.functions import upper
df = df.withColumn("name_upper", upper(col("name")))
""", language="python")

    st.markdown("### 5. Key Settings")
    rows = "".join(f"<tr><td style='font-family:Fira Code,mono'>{k}</td><td>{d}</td><td style='font-family:Fira Code,mono;color:#34d399'>{v}</td></tr>"
        for k,d,v in [
        ("spark.sql.shuffle.partitions","Partitions after shuffle (default 200)","4-200 (local: 4)"),
        ("spark.executor.memory","RAM per executor","4g"),
        ("spark.driver.memory","RAM for driver","2g"),
        ("spark.sql.autoBroadcastJoinThreshold","Broadcast if table < N bytes","10485760 (10MB)"),
        ("spark.dynamicAllocation.enabled","Auto-scale executors","true"),
        ("spark.sql.adaptive.enabled","Adaptive Query Execution","true (default 3.2+)"),
    ])
    st.markdown(f"""<table class='eq-table'><tr><th>Config</th><th>Description</th><th>Example Value</th></tr>{rows}</table>""",
                unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "Pandas ↔ PySpark Comparison":
    rows = "".join(f"<tr><td style='color:#60a5fa;font-family:Fira Code,monospace;font-size:.79rem'>{p}</td>"
                   f"<td style='color:#fbbf24;font-family:Fira Code,monospace;font-size:.79rem'>{s}</td>"
                   f"<td style='color:#9ca3af;font-size:.75rem'>{d}</td></tr>"
        for p,s,d in [
        ("pd.read_csv('f.csv')","spark.read.csv('f.csv',header=True)","Read CSV"),
        ("df.head(5)","df.show(5)","Preview rows"),
        ("df.dtypes","df.printSchema()","Column types"),
        ("df.shape","(df.count(), len(df.columns))","Dimensions"),
        ("df.describe()","df.describe().show()","Stats"),
        ("df['col']","df.select('col')","Select column"),
        ("df[['c1','c2']]","df.select('c1','c2')","Select cols"),
        ("df[df['sal']>80000]","df.filter(col('sal')>80000)","Filter"),
        ("df.query(\"dept=='Eng'\")","df.where(\"dept='Eng'\")","Query"),
        ("df.sort_values('sal',asc=False)","df.orderBy(desc('sal'))","Sort"),
        ("df.groupby('dept')['sal'].mean()","df.groupBy('dept').agg(avg('sal'))","GroupBy"),
        ("pd.merge(a,b,on='key')","a.join(b, 'key')","Join"),
        ("pd.concat([df1,df2])","df1.union(df2)","Union"),
        ("df.drop_duplicates()","df.dropDuplicates()","Deduplicate"),
        ("df.isna().sum()","df.select([count(when(isnan(c),c))])","Count nulls"),
        ("df.fillna(0)","df.fillna(0)","Fill nulls"),
        ("df.rename(columns={'a':'b'})","df.withColumnRenamed('a','b')","Rename column"),
        ("df.assign(x=df['a']+1)","df.withColumn('x', col('a')+1)","Add column"),
        ("df.drop(columns='city')","df.drop('city')","Drop column"),
        ("df.to_parquet('out.parquet')","df.write.parquet('out/')","Write Parquet"),
        ("df.toPandas()","(PySpark → Pandas)","Convert to Pandas"),
        ("spark.createDataFrame(pandas_df)","(Pandas → PySpark)","Convert from Pandas"),
    ])
    st.markdown(f"""<table class='eq-table'>
        <tr><th>🐼 Pandas</th><th>⚡ PySpark</th><th>Operation</th></tr>{rows}
    </table>""", unsafe_allow_html=True)
    callout("🔑 PySpark DataFrames are <b>lazy</b> — use <code>.show()</code>, <code>.count()</code>, or <code>.collect()</code> to trigger execution.", "tip")
    callout("Use <b>pandas_on_spark</b> (formerly Koalas) to write pandas code that runs on Spark: <code>import pyspark.pandas as ps</code>", "note")
