"""Python complete notes — data types through advanced OOP."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from utils import apply_css, section, callout, inline_run

import streamlit as st

st.set_page_config(page_title="Python Notes — PyDE", page_icon="🐍", layout="wide")
apply_css()

st.markdown('<div class="hero"><h1>🐍 Python — Complete Notes</h1>'
            '<p>Data types · Collections · OOP · Decorators · Generators · Typing · Everything</p></div>',
            unsafe_allow_html=True)

# ─── TOPICS SIDEBAR ───────────────────────────────────────────────────────────
TOPICS = ["Data Types","Collections","Control Flow","Functions & Lambda",
          "OOP — Classes & Objects","Exception Handling","Comprehensions",
          "Generators & Iterators","Decorators","Context Managers",
          "File I/O","Type Hints","Built-ins & Functools","Regular Expressions",
          "Date & Time","Collections Module","String Formatting","Useful Patterns"]

with st.sidebar:
    st.markdown("### 🐍 Python Topics")
    topic = st.radio("", TOPICS, label_visibility="collapsed")

st.markdown(f"## {topic}")

# ══════════════════════════════════════════════════════════════════════════════
if topic == "Data Types":
    callout("Python is <b>dynamically typed</b> — variable types are inferred at runtime.", "note")
    st.markdown("""
| Type | Example | Notes |
|------|---------|-------|
| `int` | `age = 30` | Unlimited precision |
| `float` | `pi = 3.14` | 64-bit IEEE 754 |
| `complex` | `z = 3+4j` | Real + imaginary |
| `bool` | `flag = True` | Subclass of int (True=1, False=0) |
| `str` | `name = "Alice"` | Immutable, Unicode |
| `bytes` | `b = b'hello'` | Immutable byte sequence |
| `bytearray` | `ba = bytearray(5)` | Mutable byte sequence |
| `NoneType` | `x = None` | Represents absence of value |
""")
    inline_run("""
# Numeric types
a = 1_000_000        # underscores for readability
b = 3.14159
c = 3 + 4j           # complex
print(f"int    : {a}, type={type(a).__name__}")
print(f"float  : {b}, type={type(b).__name__}")
print(f"complex: abs={abs(c):.2f}, type={type(c).__name__}")

# bool is a subclass of int
print(f"True + True = {True + True}")
print(f"int(False)  = {int(False)}")

# Type checking
x = 42
print(isinstance(x, int))   # True
print(isinstance(x, float)) # False

# Type conversion
print(int("42"))      # 42
print(float("3.14"))  # 3.14
print(str(100))       # '100'
print(bool(0))        # False  — falsy values: 0, '', [], {}, None
print(bool(""))       # False
""", key="dt1")

    callout("Falsy values: <code>0, 0.0, '', [], (), {}, set(), None, False</code> — everything else is truthy.", "tip")

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "Collections":
    tabs = st.tabs(["List","Tuple","Set","Dict","FrozenSet"])

    with tabs[0]:
        st.markdown("### List — ordered, mutable, allows duplicates")
        inline_run("""
nums = [3, 1, 4, 1, 5, 9, 2, 6]

# Indexing & slicing
print(nums[0])       # 3   (first)
print(nums[-1])      # 6   (last)
print(nums[2:5])     # [4, 1, 5]
print(nums[::-1])    # reversed

# Methods
nums.append(7)       # add to end
nums.insert(0, 0)    # insert at index
nums.extend([8, 9])  # add multiple
removed = nums.pop() # remove last → 9
nums.remove(1)       # remove first occurrence of 1
print(nums)

# Useful operations
print(len(nums))
print(sum(nums))
print(min(nums), max(nums))
print(sorted(nums))      # returns new list
nums.sort(reverse=True)  # in-place
print(nums.count(1))     # count occurrences
print(nums.index(5))     # find index

# List of lists (2D)
matrix = [[1,2,3],[4,5,6],[7,8,9]]
print(matrix[1][2])  # 6
""", key="list1")

    with tabs[1]:
        st.markdown("### Tuple — ordered, **immutable**, allows duplicates")
        inline_run("""
point = (10, 20)
rgb   = (255, 128, 0)
mixed = (1, "hello", 3.14, True)

# Unpacking
x, y = point
print(f"x={x}, y={y}")

# Extended unpacking
first, *rest = [1,2,3,4,5]
print(first)  # 1
print(rest)   # [2,3,4,5]

# Named tuple (better than plain tuple)
from collections import namedtuple
Employee = namedtuple('Employee', ['name', 'dept', 'salary'])
alice = Employee('Alice', 'Engineering', 95000)
print(alice.name, alice.salary)

# Tuple is faster than list for iteration
import timeit
# Tuples have no mutation methods but support len, index, count
t = (1,2,3,2,1)
print(t.count(2))  # 2
print(t.index(3))  # 2
""", key="tup1")

    with tabs[2]:
        st.markdown("### Set — unordered, **no duplicates**, mutable")
        inline_run("""
skills_a = {'Python', 'SQL', 'Pandas', 'Spark'}
skills_b = {'Python', 'Java', 'Scala', 'Spark'}

# Set operations
print("Union:        ", skills_a | skills_b)       # all skills
print("Intersection: ", skills_a & skills_b)       # common
print("Difference:   ", skills_a - skills_b)       # in A not B
print("Sym. Diff:    ", skills_a ^ skills_b)       # in one but not both

# Methods
skills_a.add('NumPy')
skills_a.discard('Pandas')   # safe remove (no error if missing)
print(skills_a)

# Membership test — O(1) vs list O(n)
print('Python' in skills_a)   # True

# Remove duplicates from list
data = [1, 2, 2, 3, 3, 3, 4]
unique = list(set(data))
print(unique)
""", key="set1")

    with tabs[3]:
        st.markdown("### Dict — key-value pairs, ordered (Python 3.7+), mutable")
        inline_run("""
emp = {'name':'Alice','dept':'Engineering','salary':95000,'years':5}

# Access
print(emp['name'])             # Alice (KeyError if missing)
print(emp.get('city','N/A'))   # N/A (safe with default)

# Update / Add
emp['salary'] = 100000
emp['city'] = 'NYC'

# Iteration
for key, val in emp.items():
    print(f"  {key}: {val}")

# Useful methods
print(list(emp.keys()))    # all keys
print(list(emp.values()))  # all values
emp2 = emp.copy()          # shallow copy
emp.update({'active':True,'level':3})

# Dict comprehension
squares = {x: x**2 for x in range(1, 6)}
print(squares)

# Nested dict
employees = {
    1: {'name':'Alice','dept':'Eng'},
    2: {'name':'Bob',  'dept':'HR'},
}
print(employees[1]['name'])

# defaultdict — auto-creates missing keys
from collections import defaultdict
groups = defaultdict(list)
for name, dept in [('Alice','Eng'),('Bob','HR'),('Charlie','Eng')]:
    groups[dept].append(name)
print(dict(groups))
""", key="dict1")

    with tabs[4]:
        st.markdown("### FrozenSet — immutable set (can be dict key)")
        inline_run("""
fs = frozenset([1, 2, 3, 3, 2])
print(fs)               # frozenset({1, 2, 3})
print(type(fs))

# Use as dict key (regular set can't be a dict key)
cache = {frozenset(['Python','SQL']): 'Data Engineer'}
print(cache)

# Still supports set operations
other = frozenset([2, 3, 4])
print(fs | other)   # union
print(fs & other)   # intersection
""", key="fs1")

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "Control Flow":
    inline_run("""
# ── if / elif / else ──────────────────────────────────────────────
salary = 92000
if salary >= 100000:
    level = 'Senior'
elif salary >= 75000:
    level = 'Mid-Senior'
elif salary >= 55000:
    level = 'Mid'
else:
    level = 'Junior'
print(f"Level: {level}")

# Ternary (one-liner)
grade = 'Pass' if salary > 60000 else 'Fail'
print(grade)

# ── for loop ──────────────────────────────────────────────────────
depts = ['Engineering','HR','Sales','Finance']
for i, dept in enumerate(depts, start=1):
    print(f"  {i}. {dept}")

# zip — iterate multiple sequences
names   = ['Alice','Bob','Charlie']
salaries= [95000, 65000, 88000]
for name, sal in zip(names, salaries):
    print(f"  {name}: ${sal:,}")

# ── while ──────────────────────────────────────────────────────────
count = 0
while count < 5:
    count += 1
print(f"counted to {count}")

# ── break / continue / else ───────────────────────────────────────
target = 88000
for sal in [95000, 65000, 88000, 72000]:
    if sal == target:
        print(f"Found target: {sal}")
        break
else:
    print("Target not found")  # runs only if loop wasn't broken

# ── match / case (Python 3.10+) ───────────────────────────────────
dept = 'Engineering'
match dept:
    case 'Engineering':
        print("Tech team")
    case 'HR':
        print("People team")
    case _:
        print("Other team")
""", key="cf1", height=380)

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "Functions & Lambda":
    inline_run("""
# ── Basic function ────────────────────────────────────────────────
def salary_band(salary: float, currency: str = 'USD') -> str:
    '''Return salary band label.'''
    if salary >= 100000: return f'{currency} Senior'
    if salary >= 70000:  return f'{currency} Mid'
    return f'{currency} Junior'

print(salary_band(105000))
print(salary_band(65000, 'EUR'))

# ── *args (variable positional) ───────────────────────────────────
def total(*values):
    return sum(values)
print(total(1, 2, 3, 4, 5))   # 15

# ── **kwargs (variable keyword) ───────────────────────────────────
def create_record(**fields):
    return fields
rec = create_record(name='Alice', dept='Eng', salary=95000)
print(rec)

# ── Unpacking into function ────────────────────────────────────────
def add(a, b, c):
    return a + b + c
nums = [1, 2, 3]
print(add(*nums))              # unpack list
d = {'a':10,'b':20,'c':30}
print(add(**d))                # unpack dict

# ── Lambda ────────────────────────────────────────────────────────
double = lambda x: x * 2
key_fn = lambda e: (e['dept'], -e['salary'])  # sort key

employees = [{'name':'Alice','dept':'Eng','salary':95000},
             {'name':'Bob',  'dept':'HR', 'salary':65000},
             {'name':'Grace','dept':'Eng','salary':105000}]
sorted_emps = sorted(employees, key=key_fn)
for e in sorted_emps:
    print(f"  {e['dept']}: {e['name']} ${e['salary']:,}")

# ── Closures ──────────────────────────────────────────────────────
def make_multiplier(factor):
    def multiply(x):
        return x * factor    # captures 'factor'
    return multiply

double = make_multiplier(2)
triple = make_multiplier(3)
print(double(5), triple(5))  # 10  15

# ── First-class functions ─────────────────────────────────────────
def apply(func, data):
    return [func(x) for x in data]

print(apply(lambda x: x**2, [1,2,3,4]))
""", key="fn1", height=450)

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "OOP — Classes & Objects":
    tabs = st.tabs(["Basics","Inheritance","Dunder Methods","Abstract","Properties"])

    with tabs[0]:
        inline_run("""
class Employee:
    company = 'TechCorp'       # class attribute (shared)

    def __init__(self, name: str, dept: str, salary: float):
        self.name   = name      # instance attribute
        self.dept   = dept
        self.salary = salary
        self._level = None      # private by convention

    def get_monthly(self) -> float:
        return self.salary / 12

    @classmethod
    def from_dict(cls, data: dict) -> 'Employee':
        '''Alternative constructor.'''
        return cls(data['name'], data['dept'], data['salary'])

    @staticmethod
    def is_senior(salary: float) -> bool:
        return salary >= 90000

    def __repr__(self):
        return f"Employee('{self.name}', '{self.dept}', {self.salary})"

    def __str__(self):
        return f"{self.name} — {self.dept} — ${self.salary:,}"

# Usage
alice = Employee('Alice', 'Engineering', 95000)
print(alice)
print(repr(alice))
print(f"Monthly: ${alice.get_monthly():,.0f}")
print(f"Senior? {Employee.is_senior(alice.salary)}")
print(f"Company: {Employee.company}")

bob = Employee.from_dict({'name':'Bob','dept':'HR','salary':65000})
print(bob)
""", key="oop1")

    with tabs[1]:
        inline_run("""
class Employee:
    def __init__(self, name, dept, salary):
        self.name, self.dept, self.salary = name, dept, salary
    def __repr__(self):
        return f"{self.__class__.__name__}('{self.name}')"

class Manager(Employee):
    def __init__(self, name, dept, salary, team_size):
        super().__init__(name, dept, salary)
        self.team_size = team_size
        self.reports = []

    def add_report(self, emp):
        self.reports.append(emp)
        return self

    def __repr__(self):
        return f"Manager('{self.name}', team={self.team_size})"

class Director(Manager):
    BONUS_RATE = 0.20
    def total_comp(self):
        return self.salary * (1 + self.BONUS_RATE)

# Multiple inheritance
class Contractor:
    def __init__(self, rate_per_day):
        self.rate = rate_per_day
    def weekly_cost(self):
        return self.rate * 5

class ContractManager(Manager, Contractor):
    def __init__(self, name, dept, salary, team_size, rate):
        Manager.__init__(self, name, dept, salary, team_size)
        Contractor.__init__(self, rate)

# MRO — Method Resolution Order
print(ContractManager.__mro__)

mgr = Manager('Alice', 'Eng', 120000, 5)
emp = Employee('Bob', 'Eng', 88000)
mgr.add_report(emp)
print(mgr, mgr.reports)

print(isinstance(mgr, Employee))  # True  (inheritance)
print(issubclass(Manager, Employee))  # True
""", key="oop2")

    with tabs[2]:
        inline_run("""
class Money:
    '''Shows key dunder (magic) methods.'''
    def __init__(self, amount, currency='USD'):
        self.amount   = amount
        self.currency = currency

    # String representation
    def __str__(self):      return f"{self.currency} {self.amount:,.2f}"
    def __repr__(self):     return f"Money({self.amount}, '{self.currency}')"

    # Arithmetic
    def __add__(self, other):
        if self.currency != other.currency:
            raise ValueError("Currency mismatch")
        return Money(self.amount + other.amount, self.currency)
    def __mul__(self, factor):  return Money(self.amount * factor, self.currency)

    # Comparison
    def __lt__(self, other):    return self.amount < other.amount
    def __eq__(self, other):    return self.amount == other.amount

    # Container protocol
    def __bool__(self):         return self.amount > 0
    def __abs__(self):          return Money(abs(self.amount), self.currency)

    # Make hashable (needed to use as dict key / in set)
    def __hash__(self):         return hash((self.amount, self.currency))

    # Context manager protocol
    def __enter__(self):        return self
    def __exit__(self, *_):     print("Money context closed"); return False

salary  = Money(95000)
bonus   = Money(10000)
total   = salary + bonus
print(total)
print(sorted([bonus, salary, Money(50000)]))

with Money(99999) as m:
    print(f"Within context: {m}")
""", key="oop3")

    with tabs[3]:
        inline_run("""
from abc import ABC, abstractmethod

class DataProcessor(ABC):
    '''Abstract base class — defines the interface.'''

    @abstractmethod
    def read(self, path: str):
        '''Must be implemented by subclass.'''
        ...

    @abstractmethod
    def transform(self, data):
        ...

    def run(self, path: str):
        '''Template method — orchestrates the workflow.'''
        data = self.read(path)
        return self.transform(data)

class CSVProcessor(DataProcessor):
    def read(self, path):
        print(f"Reading CSV: {path}")
        return [1, 2, 3, 4, 5]   # pretend data

    def transform(self, data):
        return [x * 2 for x in data]

class JSONProcessor(DataProcessor):
    def read(self, path):
        print(f"Reading JSON: {path}")
        return {'values': [10, 20, 30]}

    def transform(self, data):
        return [v + 1 for v in data['values']]

# Can't instantiate ABC directly
# DataProcessor()  ← TypeError: Can't instantiate abstract class

csv = CSVProcessor()
print(csv.run('data.csv'))

json_p = JSONProcessor()
print(json_p.run('data.json'))
""", key="oop4")

    with tabs[4]:
        inline_run("""
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self._salary = salary      # underscore = internal use

    @property
    def salary(self):
        '''Getter — accessed like an attribute.'''
        return self._salary

    @salary.setter
    def salary(self, value):
        '''Setter — validates before setting.'''
        if value < 0:
            raise ValueError(f"Salary cannot be negative: {value}")
        if value > 1_000_000:
            raise ValueError(f"Salary too high: {value}")
        self._salary = value

    @salary.deleter
    def salary(self):
        print(f"Deleting salary for {self.name}")
        del self._salary

    @property
    def monthly(self):
        '''Read-only computed property.'''
        return self._salary / 12

    @property
    def band(self):
        if self._salary >= 90000: return 'Senior'
        if self._salary >= 65000: return 'Mid'
        return 'Junior'

emp = Employee('Alice', 95000)
print(emp.salary)       # calls getter
emp.salary = 100000     # calls setter
print(emp.monthly)      # computed, read-only
print(emp.band)

try:
    emp.salary = -5000  # raises ValueError
except ValueError as e:
    print(f"Error: {e}")
""", key="oop5")

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "Exception Handling":
    inline_run("""
# ── Basic try/except ──────────────────────────────────────────────
data = {'salary': '95,000'}   # formatted string
try:
    salary = int(data['salary'])
except ValueError as e:
    print(f"ValueError: {e}")
    salary = int(data['salary'].replace(',',''))   # fix
    print(f"Recovered: {salary}")

# ── Multiple except clauses ───────────────────────────────────────
def safe_divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("Cannot divide by zero")
        return None
    except TypeError as e:
        print(f"Wrong type: {e}")
        return None
    else:
        print("Division succeeded")  # runs if NO exception
        return result
    finally:
        print("Always runs")         # always runs

print(safe_divide(10, 2))
print(safe_divide(10, 0))

# ── Custom exceptions ─────────────────────────────────────────────
class SalaryError(ValueError):
    def __init__(self, salary, reason):
        self.salary = salary
        self.reason = reason
        super().__init__(f"Invalid salary {salary}: {reason}")

def set_salary(amount):
    if amount < 0:
        raise SalaryError(amount, "cannot be negative")
    if amount > 2_000_000:
        raise SalaryError(amount, "exceeds company policy")
    return amount

try:
    set_salary(-1000)
except SalaryError as e:
    print(e)

# ── Exception chaining ────────────────────────────────────────────
try:
    try:
        int("bad_value")
    except ValueError as e:
        raise RuntimeError("Data pipeline failed") from e
except RuntimeError as e:
    print(f"{e} | caused by: {e.__cause__}")
""", key="exc1", height=400)

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "Comprehensions":
    inline_run("""
salaries = [95000, 65000, 88000, 72000, 61000, 78000, 105000]
employees = [{'name':'Alice','dept':'Eng','salary':95000},
             {'name':'Bob',  'dept':'HR', 'salary':65000},
             {'name':'Grace','dept':'Eng','salary':105000},
             {'name':'Diana','dept':'Sales','salary':72000}]

# ── List comprehension ────────────────────────────────────────────
high_sal = [s for s in salaries if s > 75000]
print("High salaries:", high_sal)

# With transformation
monthly  = [round(s/12) for s in salaries]
print("Monthly avg:", monthly)

# Nested list comprehension (flatten 2D)
matrix   = [[1,2,3],[4,5,6],[7,8,9]]
flat     = [cell for row in matrix for cell in row]
print("Flattened:", flat)

# ── Dict comprehension ────────────────────────────────────────────
name_salary = {e['name']: e['salary'] for e in employees}
print(name_salary)

# Filter + transform
senior_dict = {e['name']: e['salary'] for e in employees if e['salary'] >= 90000}
print("Seniors:", senior_dict)

# Invert dict
inverted = {v: k for k, v in name_salary.items()}
print("Inverted:", inverted)

# ── Set comprehension ─────────────────────────────────────────────
depts = {e['dept'] for e in employees}
print("Departments:", depts)

# ── Generator expression ─────────────────────────────────────────
# Like list comp but lazy — no memory allocation
gen = (s**2 for s in salaries if s > 80000)
print("Sum of squares:", sum(gen))

# More memory-efficient for large data:
total = sum(s for s in salaries)
print("Total payroll:", f"${total:,}")
""", key="comp1", height=360)

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "Generators & Iterators":
    inline_run("""
# ── Generator function (yield) ────────────────────────────────────
def count_up(start, end, step=1):
    '''Lazy range generator.'''
    current = start
    while current <= end:
        yield current
        current += step

for n in count_up(1, 5):
    print(n, end=' ')
print()

# Generator saves memory — processes one item at a time
def read_large_csv_chunks(size=1000):
    '''Simulate reading file in chunks.'''
    for chunk_id in range(5):
        yield f"chunk_{chunk_id}: {size} rows"   # pretend yield

for chunk in read_large_csv_chunks():
    print(chunk)

# ── send() — two-way generator ────────────────────────────────────
def running_total():
    total = 0
    while True:
        value = yield total
        if value is None: break
        total += value

rt = running_total()
next(rt)            # prime the generator
print(rt.send(10))  # 10
print(rt.send(20))  # 30
print(rt.send(15))  # 45

# ── Iterator protocol ─────────────────────────────────────────────
class SalaryRange:
    def __init__(self, salaries, min_sal):
        self.salaries = salaries
        self.min_sal  = min_sal
        self.idx      = 0

    def __iter__(self):
        return self

    def __next__(self):
        while self.idx < len(self.salaries):
            s = self.salaries[self.idx]
            self.idx += 1
            if s >= self.min_sal:
                return s
        raise StopIteration

for s in SalaryRange([95000,65000,88000,72000,61000], 80000):
    print(s)

# ── itertools ─────────────────────────────────────────────────────
import itertools
groups = itertools.groupby([1,1,2,2,2,3], key=lambda x: x)
for k, g in groups:
    print(f"{k}: {list(g)}")
""", key="gen1", height=400)

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "Decorators":
    inline_run("""
import functools, time

# ── Basic decorator ───────────────────────────────────────────────
def timer(func):
    @functools.wraps(func)   # preserve metadata
    def wrapper(*args, **kwargs):
        start  = time.perf_counter()
        result = func(*args, **kwargs)
        end    = time.perf_counter()
        print(f"⏱ {func.__name__} took {(end-start)*1000:.2f}ms")
        return result
    return wrapper

@timer
def process_data(n):
    return sum(range(n))

print(process_data(1_000_000))

# ── Decorator with arguments ───────────────────────────────────────
def retry(max_attempts=3, delay=0.1):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_attempts - 1:
                        raise
                    print(f"Attempt {attempt+1} failed: {e}, retrying...")
                    time.sleep(delay)
        return wrapper
    return decorator

@retry(max_attempts=3)
def unstable_api():
    import random
    if random.random() < 0.7:
        raise ConnectionError("API timeout")
    return "Success"

try:
    print(unstable_api())
except ConnectionError as e:
    print(f"All attempts failed: {e}")

# ── Caching decorator ─────────────────────────────────────────────
@functools.lru_cache(maxsize=128)
def fibonacci(n):
    if n <= 1: return n
    return fibonacci(n-1) + fibonacci(n-2)

print(fibonacci(50))
print(fibonacci.cache_info())

# ── Class decorator ───────────────────────────────────────────────
def singleton(cls):
    instances = {}
    @functools.wraps(cls)
    def get_instance(*args, **kwargs):
        if cls not in instances:
            instances[cls] = cls(*args, **kwargs)
        return instances[cls]
    return get_instance

@singleton
class Config:
    def __init__(self):
        self.debug = False

c1, c2 = Config(), Config()
print(c1 is c2)   # True — same instance
""", key="dec1", height=420)

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "Context Managers":
    inline_run("""
# ── Built-in with statement ───────────────────────────────────────
# File is automatically closed even if an exception occurs
with open('/dev/null', 'w') as f:   # cross-platform null
    pass   # normally: f.write(data)
print("File closed:", f.closed)

# ── Custom class-based context manager ────────────────────────────
class DatabaseConnection:
    def __init__(self, host, port=5432):
        self.host = host
        self.port = port
        self.conn = None

    def __enter__(self):
        print(f"Connecting to {self.host}:{self.port}")
        self.conn = f"Connection<{self.host}>"   # simulate
        return self.conn

    def __exit__(self, exc_type, exc_val, exc_tb):
        print(f"Closing connection")
        self.conn = None
        if exc_type:
            print(f"Exception during context: {exc_val}")
        return False   # don't suppress exceptions

with DatabaseConnection('localhost') as conn:
    print(f"Using: {conn}")

# ── contextlib.contextmanager decorator ───────────────────────────
from contextlib import contextmanager, suppress

@contextmanager
def timer(label=''):
    start = __import__('time').perf_counter()
    try:
        yield
    finally:
        elapsed = (__import__('time').perf_counter() - start) * 1000
        print(f"⏱ {label}: {elapsed:.2f}ms")

with timer("list creation"):
    data = list(range(100_000))

# suppress — ignore specific exceptions
with suppress(FileNotFoundError):
    open('nonexistent.txt')
print("No error raised (suppressed)")

# Multiple context managers
# with open('a.txt') as f1, open('b.txt') as f2:
#     ...
""", key="cm1", height=380)

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "File I/O":
    inline_run("""
import io, json, csv

# ── Text file (using StringIO to simulate) ────────────────────────
sample = "Alice,Engineering,95000\\nBob,HR,65000\\nCharlie,Engineering,88000"
buf = io.StringIO(sample)

for line in buf:
    name, dept, salary = line.strip().split(',')
    print(f"  {name}: {dept} — ${int(salary):,}")

# ── CSV with csv module ────────────────────────────────────────────
csv_data = io.StringIO("name,dept,salary\\nAlice,Eng,95000\\nBob,HR,65000")
reader = csv.DictReader(csv_data)
rows = list(reader)
print("CSV rows:", rows)

# Write CSV
output = io.StringIO()
writer = csv.DictWriter(output, fieldnames=['name','dept','salary'])
writer.writeheader()
writer.writerows(rows)
print("Written CSV:", output.getvalue()[:50])

# ── JSON ──────────────────────────────────────────────────────────
employee = {'name':'Alice','dept':'Engineering','salary':95000}
json_str = json.dumps(employee, indent=2)
print(json_str)
parsed  = json.loads(json_str)
print(parsed['name'])

# ── pathlib (modern file path handling) ───────────────────────────
from pathlib import Path
p = Path('/tmp/test_pylearn')
p.mkdir(exist_ok=True)

file = p / 'sample.txt'
file.write_text('Hello, Data Engineer!')
print(file.read_text())
print(f"Exists: {file.exists()}, Size: {file.stat().st_size} bytes")
file.unlink()   # delete
p.rmdir()
""", key="fio1", height=360)

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "Type Hints":
    inline_run("""
from typing import Optional, Union, List, Dict, Tuple, Any, Callable, TypeVar

# ── Basic type hints ──────────────────────────────────────────────
def greet(name: str, times: int = 1) -> str:
    return (f"Hello, {name}! " * times).strip()

print(greet("Alice"))
print(greet("Bob", 3))

# ── Optional (value or None) ──────────────────────────────────────
def find_employee(emp_id: int, db: Dict[int, str]) -> Optional[str]:
    return db.get(emp_id)

db = {1: 'Alice', 2: 'Bob'}
print(find_employee(1, db))    # Alice
print(find_employee(99, db))   # None

# ── Union — multiple possible types ──────────────────────────────
def format_salary(salary: Union[int, float]) -> str:
    return f"${salary:,.2f}"
print(format_salary(95000))
print(format_salary(95000.50))

# ── Generic collections ───────────────────────────────────────────
def avg_salary(salaries: List[float]) -> float:
    return sum(salaries) / len(salaries)
print(avg_salary([95000.0, 65000.0, 88000.0]))

# ── Callable type hint ────────────────────────────────────────────
def apply_transform(data: List[float], fn: Callable[[float], float]) -> List[float]:
    return [fn(x) for x in data]
print(apply_transform([1.0,2.0,3.0], lambda x: x**2))

# ── TypeVar — generic functions ───────────────────────────────────
T = TypeVar('T')
def first_item(lst: List[T]) -> Optional[T]:
    return lst[0] if lst else None
print(first_item([10, 20, 30]))
print(first_item([]))

# ── Python 3.10+ shorthand ─────────────────────────────────────────
# def process(x: int | float | None) -> str: ...  # same as Union
""", key="hints1", height=380)

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "Built-ins & Functools":
    inline_run("""
from functools import reduce, partial, lru_cache

data = [95000, 65000, 88000, 72000, 61000, 78000, 105000]

# ── map — apply function to each item ─────────────────────────────
monthly = list(map(lambda s: round(s/12), data))
print("Monthly:", monthly)

# ── filter — keep items matching condition ─────────────────────────
high = list(filter(lambda s: s > 80000, data))
print("High earners:", high)

# ── reduce — fold into single value ───────────────────────────────
total = reduce(lambda acc, s: acc + s, data)
print("Total payroll:", f"${total:,}")

# ── zip — combine iterables ────────────────────────────────────────
names = ['Alice','Bob','Charlie','Diana','Eve','Frank','Grace']
for name, sal in zip(names, data):
    print(f"  {name}: ${sal:,}")

# ── enumerate — index + value ─────────────────────────────────────
for i, (name, sal) in enumerate(zip(names, data), 1):
    print(f"  {i}. {name}")

# ── sorted with key ───────────────────────────────────────────────
employees = list(zip(names, data))
by_salary = sorted(employees, key=lambda x: x[1], reverse=True)
print(by_salary[:3])

# ── any / all ─────────────────────────────────────────────────────
print(any(s > 100000 for s in data))    # True
print(all(s > 50000 for s in data))     # True

# ── partial — pre-fill arguments ──────────────────────────────────
def raise_salary(amount, pct):
    return amount * (1 + pct/100)
raise_10pct = partial(raise_salary, pct=10)
print(list(map(raise_10pct, [90000, 75000, 60000])))

# ── lru_cache — memoization ───────────────────────────────────────
@lru_cache(maxsize=None)
def fib(n):
    return n if n <= 1 else fib(n-1) + fib(n-2)
print([fib(i) for i in range(10)])
""", key="blt1", height=420)

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "Regular Expressions":
    inline_run("""
import re

text = "Employees: Alice (alice@techcorp.com) — $95,000; Bob (bob@techcorp.com) — $65,000"

# ── Basic patterns ────────────────────────────────────────────────
# .   any char     \\d  digit      \\w  word char   \\s  whitespace
# *   0 or more    +   1 or more  ?   0 or 1      {n} exactly n

# Find emails
emails = re.findall(r'[\w.+-]+@[\w-]+\.\w+', text)
print("Emails:", emails)

# Find salaries
salaries = re.findall(r'\$[\d,]+', text)
print("Salaries:", salaries)

# ── Groups ────────────────────────────────────────────────────────
pattern = r'(\w+)\s+\(([\w.@]+)\)\s+—\s+\$([\d,]+)'
for match in re.finditer(pattern, text):
    name, email, salary = match.groups()
    sal_int = int(salary.replace(',',''))
    print(f"  {name}: {email}, ${sal_int:,}")

# ── re.sub — replace ─────────────────────────────────────────────
masked = re.sub(r'[\w.+-]+@[\w-]+\.\w+', '[EMAIL REDACTED]', text)
print(masked)

# ── Named groups ──────────────────────────────────────────────────
date_str = "2024-07-15"
m = re.match(r'(?P<year>\\d{4})-(?P<month>\\d{2})-(?P<day>\\d{2})', date_str)
if m:
    print(m.group('year'), m.group('month'), m.group('day'))

# ── Compile for reuse ─────────────────────────────────────────────
email_re = re.compile(r'[\\w.+-]+@[\\w-]+\\.\\w+', re.IGNORECASE)
test_emails = ["alice@TECHCORP.com", "not-an-email", "bob.smith@company.org"]
for e in test_emails:
    if email_re.match(e):
        print(f"  Valid: {e}")
    else:
        print(f"  Invalid: {e}")
""", key="re1", height=380)

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "Date & Time":
    inline_run("""
from datetime import datetime, date, timedelta, timezone
import time

# ── datetime basics ───────────────────────────────────────────────
now = datetime.now()
today = date.today()
print(f"Now:   {now}")
print(f"Today: {today}")

# ── Formatting & parsing ──────────────────────────────────────────
formatted = now.strftime("%Y-%m-%d %H:%M:%S")
print(f"Formatted: {formatted}")

parsed = datetime.strptime("2024-07-15 09:30:00", "%Y-%m-%d %H:%M:%S")
print(f"Parsed: {parsed}")

# ISO format
print(now.isoformat())
print(datetime.fromisoformat("2024-07-15T09:30:00"))

# ── timedelta — date arithmetic ───────────────────────────────────
hire_date = datetime(2019, 3, 15)
tenure = now - hire_date
print(f"Tenure: {tenure.days} days = {tenure.days//365} years")

next_review = hire_date + timedelta(days=365*5 + 60)
print(f"5-year review: {next_review.date()}")

# ── Timestamps ────────────────────────────────────────────────────
ts = now.timestamp()           # Unix timestamp
print(f"Timestamp: {ts:.0f}")
back = datetime.fromtimestamp(ts)
print(f"Back: {back}")

# ── Timezone-aware ────────────────────────────────────────────────
utc_now = datetime.now(timezone.utc)
print(f"UTC: {utc_now}")

# ── pandas datetime integration ───────────────────────────────────
import pandas as pd
dates = pd.date_range('2024-01-01', periods=5, freq='W')  # weekly
df = pd.DataFrame({'date': dates, 'value': range(5)})
df['year']  = df['date'].dt.year
df['month'] = df['date'].dt.month
df['week']  = df['date'].dt.isocalendar().week
print(df)
""", key="dt1_", height=380)

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "Collections Module":
    inline_run("""
from collections import Counter, defaultdict, OrderedDict, deque, namedtuple, ChainMap

# ── Counter ───────────────────────────────────────────────────────
departments = ['Eng','HR','Eng','Sales','HR','Eng','Finance','Eng']
dept_count = Counter(departments)
print("Dept counts:", dict(dept_count))
print("Top 2:", dept_count.most_common(2))

words = "the quick brown fox jumps over the lazy dog the fox"
wc = Counter(words.split())
print("Top words:", wc.most_common(3))

# ── defaultdict ───────────────────────────────────────────────────
employees = [('Alice','Eng'),('Bob','HR'),('Charlie','Eng'),('Diana','Sales'),('Eve','HR')]
by_dept = defaultdict(list)
for name, dept in employees:
    by_dept[dept].append(name)
print(dict(by_dept))

# Count with default 0
word_freq = defaultdict(int)
for w in words.split():
    word_freq[w] += 1
print(dict(sorted(word_freq.items(), key=lambda x:-x[1])[:5]))

# ── deque — double-ended queue ────────────────────────────────────
history = deque(maxlen=3)    # only keep last 3
for cmd in ['SELECT *','INSERT INTO','UPDATE emp','DELETE FROM','DROP TABLE']:
    history.append(cmd)
print("Last 3 queries:", list(history))

history.appendleft('ROLLBACK')   # add to front
print("After rollback:", list(history))

# ── namedtuple ────────────────────────────────────────────────────
Employee = namedtuple('Employee', ['name','dept','salary','years'])
alice = Employee('Alice','Engineering',95000,5)
print(alice.name, alice.salary)
print(alice._asdict())   # convert to dict
alice2 = alice._replace(salary=100000)  # immutable update
print(alice2)

# ── ChainMap ──────────────────────────────────────────────────────
defaults = {'debug':False,'timeout':30,'retries':3}
overrides = {'debug':True,'timeout':10}
config = ChainMap(overrides, defaults)
print(config['debug'])    # True (from overrides)
print(config['retries'])  # 3 (from defaults)
""", key="col1", height=400)

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "String Formatting":
    inline_run("""
name, salary, dept, years = 'Alice', 95000, 'Engineering', 5

# ── f-strings (Python 3.6+) — recommended ─────────────────────────
print(f"Name: {name}, Salary: ${salary:,}, Dept: {dept}")

# Expressions in f-strings
print(f"Monthly: ${salary/12:,.0f}")
print(f"Senior: {salary >= 90000}")

# Alignment
print(f"{'Name':<15} {'Dept':<15} {'Salary':>10}")
print(f"{name:<15} {dept:<15} {salary:>10,}")

# Debug with = (Python 3.8+)
print(f"{salary=}")           # salary=95000
print(f"{salary/12=:.2f}")    # salary/12=7916.67

# Nested f-strings
width = 10
print(f"{'Alice':>{width}}")

# ── format() method ────────────────────────────────────────────────
tmpl = "Employee: {name:20s} | Dept: {dept:15s} | ${salary:>10,.0f}"
print(tmpl.format(name=name, dept=dept, salary=salary))

# Positional
print("({0}, {1}) — year {0}".format(2024, 'Q3'))

# ── % formatting (old style) ───────────────────────────────────────
print("Name: %s, Salary: $%d" % (name, salary))
print("PI = %.4f" % 3.14159)

# ── Format specs ──────────────────────────────────────────────────
# :,    → thousands separator       :>10  → right align width 10
# :.2f  → 2 decimal places          :<10  → left align
# :05d  → zero-pad to 5 digits      :^10  → centre align
# :b    → binary  :o → octal  :x → hex  :e → scientific notation
print(f"{3.14159:.4f}")       # 3.1416
print(f"{1000000:_}")         # 1_000_000
print(f"{255:#x}")            # 0xff
print(f"{42:08b}")            # 00101010
print(f"{1_234_567:.2e}")     # 1.23e+06
""", key="strfmt1", height=380)

# ══════════════════════════════════════════════════════════════════════════════
elif topic == "Useful Patterns":
    inline_run("""
# ── Singleton pattern ─────────────────────────────────────────────
class SparkConfig:
    _instance = None
    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    def __init__(self, master='local'):
        self.master = master

c1 = SparkConfig('local[4]')
c2 = SparkConfig()
print(c1 is c2)    # True

# ── Factory pattern ────────────────────────────────────────────────
class DataReader:
    @staticmethod
    def create(fmt: str):
        readers = {
            'csv':     lambda: "CSVReader",
            'parquet': lambda: "ParquetReader",
            'json':    lambda: "JSONReader",
        }
        if fmt not in readers:
            raise ValueError(f"Unsupported format: {fmt}")
        return readers[fmt]()

print(DataReader.create('csv'))
print(DataReader.create('parquet'))

# ── Observer pattern ───────────────────────────────────────────────
class Pipeline:
    def __init__(self):
        self._listeners = []
    def subscribe(self, fn):
        self._listeners.append(fn); return self
    def emit(self, event):
        for fn in self._listeners:
            fn(event)

pipe = Pipeline()
pipe.subscribe(lambda e: print(f"Log: {e}"))
pipe.subscribe(lambda e: print(f"Alert: {e}") if 'error' in e.lower() else None)
pipe.emit("Job started")
pipe.emit("Error: OOM in stage 3")

# ── Strategy pattern ───────────────────────────────────────────────
def process(data, strategy):
    return strategy(data)

sum_strategy   = sum
avg_strategy   = lambda d: sum(d)/len(d)
max_strategy   = max

nums = [95000, 65000, 88000]
for name, fn in [('Sum', sum_strategy),('Avg', avg_strategy),('Max', max_strategy)]:
    print(f"{name}: {fn(nums):.0f}")
""", key="pat1", height=400)
