# TASK-HPDA-03 — Three Clinic SQL Questions

A beginner-friendly healthcare data analytics portfolio project using **SQLite**, **SQL**, **CSV**, and **Python / Jupyter Notebook** to answer three clinic appointment questions on a small fictional dataset.

> **Data notice:** All records in this repository are **100% fictional and synthetic** (provided by EdBytes under CC0 1.0 for learning). No real patient information is included, and no medical or treatment claim is made.

---

## Project Objectives

1. Load and query the supplied fictional `clinic` table in SQLite.
2. Answer **exactly three** SQL questions:
   - **Query 1:** Find Cardiology appointments with a waiting time **greater than 30 minutes**.
   - **Query 2:** Count **scheduled appointments** by department.
   - **Query 3:** Calculate the **average valid waiting minutes**, excluding `NULL` waiting times for no-shows.
3. Document `NULL` handling, boundary testing (`30` minutes vs `> 30` minutes), and verification results.
4. Package the work cleanly for GitHub portfolio presentation.

---

## Key Results

| Check | Expected | Actual |
|---|---|---|
| Total scheduled appointments | 6 | 6 |
| Attended appointments | 4 | 4 |
| No-shows (`NULL` wait) | 2 | 2 |
| Query 1: Cardiology wait > 30 min | V02 | **V02** (45.0 min) |
| Query 2: Department counts | General 3, Cardiology 2, Pediatrics 1 | **General 3, Cardiology 2, Pediatrics 1** |
| Query 3: Average valid waiting time | 27.5 min | **27.5 min** |

---

## Tools & Technologies

- **SQLite 3** (`sqlite3` CLI and Python `sqlite3` module)
- **SQL** (`CREATE TABLE`, `INSERT`, `SELECT`, `WHERE`, `GROUP BY`, `COUNT(*)`, `AVG()`, `ORDER BY`)
- **CSV** (`appointments.csv`, `cases.csv`)
- **Python 3 / Jupyter Notebook** (`analysis.ipynb` for `cases.csv` exploration)

---

## SQL Concepts Practised

- Filtering rows with `WHERE` and compound conditions (`AND`)
- Strict boundary comparisons (`WaitMinutes > 30` excludes exactly `30`)
- Handling `NULL` values properly (`NULL` is not `0`; `AVG()` skips `NULL`; comparisons with `NULL` never evaluate to true)
- Counting all scheduled rows with `COUNT(*)` vs non-NULL measurements with `COUNT(WaitMinutes)`
- Grouping and sorting results with `GROUP BY` and `ORDER BY`
- Verifying queries from a clean database rebuild

---

## Repository Structure

```text
TASK-HPDA-03-Clinic-SQL/
├── README.md                 # Project landing page (this file)
├── REPORT.md                 # Full beginner-friendly project report
├── clinic_report.md          # Concise SQL-focused report
├── clinic_analysis.sql       # Final executable SQL script (3 answer queries)
├── clinic.db                 # SQLite database built from clinic_analysis.sql
├── analysis.ipynb            # Executed Jupyter notebook (cases.csv analysis)
├── appointments.csv          # Original supplied fictional appointments dataset
├── cases.csv                 # Original supplied fictional cases dataset
├── practice.sql              # Original supplied starter SQL script
├── CLINIC-GUIDE.md           # Original supplied clinic guide
├── PASS-CHECKLIST.md         # Original supplied pass checklist
├── START-HERE.md             # Original supplied starter overview
├── guide.md                  # Original supplied task guide
├── LICENSE.txt               # CC0 1.0 licence notice from starter pack
├── requirements.txt          # Python packages for analysis.ipynb only
├── .gitignore                # Excludes caches and temporary files
├── tests/
│   └── run_tests.py          # Automated validation & boundary test suite (24 checks)
├── outputs/
│   ├── query_results.txt     # Raw SQLite output from clinic_analysis.sql
│   ├── query_results.md      # Formatted query output tables
│   ├── test_results.txt      # Raw automated test output (24 passed, 0 failed)
│   └── console_output.txt    # Combined terminal transcript
└── screenshots/
    └── query_and_test_output.png  # Rendered view of real outputs/ files
```

---

## How to Run the Project

### 1. Run the SQL script in SQLite

```bash
sqlite3 -header -column clinic.db < clinic_analysis.sql
```

This rebuilds the `clinic` table from scratch, inserts the 6 fictional appointments, and prints the outputs of all 3 required queries.

### 2. Run the automated tests

```bash
python3 tests/run_tests.py
```

Requires only the Python standard library. It verifies the clean rebuild, all 3 queries, CSV consistency, `NULL` handling, the 30-minute boundary test (on a temporary copy), and that the deliverable `clinic.db` remains unchanged.

### 3. Open the Jupyter notebook (optional)

```bash
pip install -r requirements.txt
jupyter notebook analysis.ipynb
```

`analysis.ipynb` analyses `cases.csv` (not appointment data) using `pandas`, `matplotlib`, and `sqlite3`.

---

## Reports & Documentation

- Full project report: [`REPORT.md`](REPORT.md)
- SQL-only report: [`clinic_report.md`](clinic_report.md)
- Formatted query outputs: [`outputs/query_results.md`](outputs/query_results.md)

---

## Licence

The synthetic worksheets, code, and teaching assets from the starter pack are provided by EdBytes under **CC0 1.0** for unrestricted learning and reuse. See [`LICENSE.txt`](LICENSE.txt).
