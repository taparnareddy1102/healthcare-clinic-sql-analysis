# Healthcare Clinic SQL Analysis

### Healthcare Operations Analytics | SQLite | SQL | Python | Data Analysis

[![SQL](https://img.shields.io/badge/SQL-SQLite-blue)](https://www.sqlite.org/)
[![Python](https://img.shields.io/badge/Python-3.x-yellow)](https://www.python.org/)
[![Jupyter](https://img.shields.io/badge/Notebook-Jupyter-orange)](https://jupyter.org/)
[![Domain](https://img.shields.io/badge/Domain-Healthcare-green)](https://github.com/)

## Project Overview

This project demonstrates how SQL and data analytics can be applied to healthcare clinic operations to answer practical business questions.

Using a fictional clinic appointment dataset, the project explores appointment scheduling, departmental workload, and patient waiting times.

The objective is to transform structured healthcare data into meaningful insights that can support operational monitoring and data-driven decision-making.

## Business Problem

Healthcare clinics need to monitor appointment operations to understand patient waiting times, departmental activity, and scheduling patterns.

This project uses SQL queries to investigate three important operational questions and generate structured outputs for analysis.

## Business Questions

### 1. Cardiology Waiting Time Analysis
Identify Cardiology appointments with waiting times greater than 30 minutes.

**Business purpose:** Highlight appointments with longer waiting times for operational review.

### 2. Scheduled Visits by Department
Calculate the number of scheduled visits across different departments.

**Business purpose:** Understand appointment distribution and departmental workload.

### 3. Average Valid Patient Waiting Time
Calculate the average waiting time using valid waiting-time records while excluding no-show appointments and missing waiting-time values.

**Business purpose:** Provide a more meaningful waiting-time measure based on valid appointment records.

## Technology Stack

| Technology | Purpose |
|---|---|
| SQLite | Database management |
| SQL | Data querying and analysis |
| Python | Supporting data analysis |
| Jupyter Notebook | Interactive analysis |
| CSV | Dataset storage |
| Markdown | Project documentation |

## Project Structure

```text
TASK-HPDA-03-Clinic-SQL/
│
├── README.md
├── START-HERE.md
├── CLINIC-GUIDE.md
├── REPORT.md
├── clinic_report.md
├── guide.md
├── PASS-CHECKLIST.md
├── LICENSE.txt
│
├── appointments.csv
├── cases.csv
├── clinic.db
│
├── clinic_analysis.sql
├── practice.sql
├── analysis.ipynb
├── requirements.txt
│
├── outputs/
│   ├── console_output.txt
│   ├── query_results.md
│   ├── query_results.txt
│   └── test_results.txt
│
├── screenshots/
│   └── query_and_test_output.png
│
└── tests/
    └── run_tests.py
```

## Analysis Workflow

1. Organize the fictional clinic appointment data.
2. Work with the SQLite database.
3. Write SQL queries to answer the three business questions.
4. Apply filtering and aggregation to extract relevant information.
5. Generate query outputs.
6. Validate the project using the included test script.
7. Document the findings and analysis workflow.

## Key SQL Concepts Demonstrated

- SELECT statements
- WHERE conditions
- Aggregate functions
- GROUP BY
- ORDER BY
- NULL handling
- Filtering appointment records
- Average calculations
- Department-wise analysis

## How to Run the Project

### Prerequisites

- Python 3.x
- SQLite
- Jupyter Notebook (optional)

### Step 1: Clone the repository

```bash
git clone https://github.com/taparnareddy1102/healthcare-clinic-sql-analysis.git
```

### Step 2: Navigate to the project folder

```bash
cd healthcare-clinic-sql-analysis
```

### Step 3: Run the SQL analysis

Open `clinic.db` using an SQLite-compatible database tool and execute:

```text
clinic_analysis.sql
```

### Step 4: Run the Python validation script

```bash
python tests/run_tests.py
```

### Step 5: Explore the Jupyter Notebook

Open `analysis.ipynb` to review the supporting analysis.

## Project Deliverables

- SQLite database containing fictional clinic data.
- SQL queries addressing three healthcare operational questions.
- Python/Jupyter Notebook for supporting analysis.
- Query results and console outputs.
- Test script and validation results.
- Project report and documentation.

## Skills Demonstrated

**Technical Skills**
- SQL and SQLite
- Data querying and filtering
- Data aggregation
- Python fundamentals
- Data validation
- Analytical documentation

**Business Analysis Skills**
- Business question identification
- Healthcare operations analysis
- Translating business problems into SQL queries
- Interpreting operational data
- Data-driven decision support

## Dataset Disclaimer

This project uses fictional healthcare appointment data created for educational and portfolio purposes.

It does not contain real patient records or confidential healthcare information.

## Project Information

| Field | Details |
|---|---|
| Project | Three Clinic SQL Questions |
| Task ID | TASK-HPDA-03 |
| Domain | Healthcare Data Analytics |
| Database | SQLite |
| Query Language | SQL |
| Supporting Tools | Python, Jupyter Notebook |
| Repository | [GitHub Repository](https://github.com/taparnareddy1102/healthcare-clinic-sql-analysis) |

## Conclusion

This project demonstrates the application of SQL-based analysis to healthcare clinic operations.

By answering three practical business questions, it showcases how structured data can be used to examine waiting times, appointment scheduling, and departmental activity.

The project forms part of my healthcare and pharmaceutical business analytics portfolio.

---

**Thank you for visiting this project!**
