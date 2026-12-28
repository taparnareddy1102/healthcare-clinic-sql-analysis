# Milestone 4 - Three Clinic SQL Questions

**Task ID:** TASK-HPDA-03
**Domain:** Healthcare Data Analytics
**Technology:** SQLite, SQL, CSV, Python / Jupyter Notebook
**Data:** 100% fictional and synthetic - no real patient information

---

## 1. Project overview

This project answers three simple questions about a fictional clinic's appointment
data using SQLite. One small table holds six scheduled visits. From it we find the
Cardiology visits that waited more than 30 minutes, count the scheduled visits in
each department, and calculate the average waiting time of the visits that were
actually attended.

The goal of the project is to practise the core SQL skills a beginner data analyst
needs: filtering with `WHERE`, grouping and counting with `GROUP BY`, and
aggregating with `AVG()`. It also practices careful handling of missing values,
because two of the six visits are no-shows and have no waiting time recorded.

Everything in this report was produced by running real SQL against a real SQLite
database. The commands and their raw output are saved in `outputs/`.

---

## 2. Problem statement

A fictional clinic has recorded six scheduled appointments. The clinic manager wants
three answers:

1. Which Cardiology appointments had a waiting time **greater than 30 minutes**?
2. How many **scheduled appointments** does each department have?
3. What is the **average valid waiting time**, given that no-shows have no waiting
   time recorded?

The data must be stored in SQLite, and each question must be answered with one SQL
query. The final deliverable contains exactly three answer queries.

---

## 3. Dataset description

The appointment data comes from the supplied starter file `appointments.csv` and is
also stored in the SQLite table `clinic`. There are six rows, one per scheduled
visit.

| VisitID | AppointmentDate | Department | ArrivalTime | ConsultationTime | Attendance | WaitMinutes |
|---------|-----------------|------------|-------------|------------------|------------|-------------|
| V01     | 2026-01-05      | General    | 09:00       | 09:25            | Attended   | 25          |
| V02     | 2026-01-05      | Cardiology | 10:00       | 10:45            | Attended   | 45          |
| V03     | 2026-01-05      | Pediatrics | 11:00       | 11:10            | Attended   | 10          |
| V04     | 2026-01-05      | Cardiology |             |                  | No-show    | *(blank)*   |
| V05     | 2026-01-05      | General    | 09:30       | 10:00            | Attended   | 30          |
| V06     | 2026-01-05      | General    |             |                  | No-show    | *(blank)*   |

Key facts:

* **6** scheduled appointments in total.
* **4** attended appointments with a recorded waiting time.
* **2** no-shows (V04 and V06) with **no** waiting time. In the CSV the waiting time
  cell is blank; in the database it is stored as `NULL`.
* Waiting time is recorded in whole minutes.

A second supplied file, `cases.csv`, holds six fictional cases with an age band and
a department. It is used only by the notebook `analysis.ipynb` for counting and
grouping practice. It is not appointment data and it is not used for any medical
conclusion.

---

## 4. Database schema

The table is created by `clinic_analysis.sql` and stored in `clinic.db`.

```sql
CREATE TABLE clinic (
    VisitID     TEXT PRIMARY KEY,   -- unique visit identifier (V01 ... V06)
    Department  TEXT,               -- clinic department
    WaitMinutes REAL                -- waiting minutes; NULL = no-show
);
```

The six supplied rows are inserted exactly as given in the starter script
`practice.sql`:

| VisitID | Department | WaitMinutes |
|---------|------------|-------------|
| V01     | General    | 25          |
| V02     | Cardiology | 45          |
| V03     | Pediatrics | 10          |
| V04     | Cardiology | NULL        |
| V05     | General    | 30          |
| V06     | General    | NULL        |

---

## 5. The three SQL queries

These are the only three answer queries in the project. The full executable script
is `clinic_analysis.sql`.

### Query 1 - Cardiology appointments with a waiting time greater than 30 minutes

```sql
SELECT
    VisitID,
    Department,
    WaitMinutes
FROM clinic
WHERE Department = 'Cardiology'
  AND WaitMinutes > 30
ORDER BY VisitID;
```

### Query 2 - Count of scheduled appointments by department

```sql
SELECT
    Department,
    COUNT(*) AS ScheduledAppointments
FROM clinic
GROUP BY Department
ORDER BY ScheduledAppointments DESC, Department ASC;
```

### Query 3 - Average valid waiting minutes, excluding NULL no-show waits

```sql
SELECT
    AVG(WaitMinutes) AS AverageValidWaitMinutes
FROM clinic;
```

---

## 6. Output tables

The outputs below are the real results returned by SQLite.

### Output for Query 1

| VisitID | Department | WaitMinutes |
|---------|------------|-------------|
| V02     | Cardiology | 45.0        |

### Output for Query 2

| Department | ScheduledAppointments |
|------------|-----------------------|
| General    | 3                     |
| Cardiology | 2                     |
| Pediatrics | 1                     |

### Output for Query 3

| AverageValidWaitMinutes |
|-------------------------|
| 27.5                    |

---

## 7. Explanation of the results

**Query 1** returns only **V02**, the Cardiology visit that waited 45 minutes.
V04 is also a Cardiology visit, but it is a no-show with a `NULL` waiting time, so
it is not a visit that "waited more than 30 minutes". V05 waited exactly 30 minutes,
which is not *greater than* 30, so it is excluded as well.

**Query 2** counts every scheduled row, including no-shows, because a no-show is
still an appointment that was scheduled. General has three scheduled visits
(V01, V05, V06), Cardiology has two (V02, V04) and Pediatrics has one (V03). The
counts add up to six, which matches the total number of rows in the table.

**Query 3** returns **27.5 minutes**. Only the four attended visits have a waiting
time: 25, 45, 10 and 30. Their average is (25 + 45 + 10 + 30) / 4 = 110 / 4 = 27.5.
The two no-shows do not affect the average because their waiting time is `NULL`.

---

## 8. NULL handling and no-show treatment

Missing values are the most important detail in this dataset, so they are handled
deliberately.

* A no-show has no arrival time and no consultation time, so no waiting time can be
  calculated. In the CSV the cell is left blank, and in SQLite it is stored as
  `NULL` rather than as `0`. This distinction matters: a wait of `0` would be a real
  measurement and would change the average, while `NULL` means "not applicable".
* **`AVG()` skips `NULL` values automatically.** `AVG(WaitMinutes)` divides the sum
  of the waiting times by the number of *non-NULL* waiting times. It therefore
  averages the four attended visits only. This behaviour was confirmed by comparing
  it with a manual calculation (`SUM(WaitMinutes) / COUNT(WaitMinutes)`), which
  gives the same 27.5 minutes.
* **`COUNT(*)` and `COUNT(column)` behave differently.** `COUNT(*)` counts all six
  rows, while `COUNT(WaitMinutes)` counts only the four rows with a value. Query 2
  uses `COUNT(*)` on purpose, because a no-show is still a scheduled appointment.
* **Comparisons with `NULL` are never true.** `NULL > 30` evaluates to `NULL`, not to
  true, so the no-show V04 is filtered out of Query 1 without any extra code. This
  is the correct behaviour here, but it is worth stating explicitly so the result is
  not mistaken for an oversight.

---

## 9. Testing

All tests were run for real. The automated suite is `tests/run_tests.py`; its full
output is saved in `outputs/test_results.txt` and `outputs/console_output.txt`.
It passed **24 checks with 0 failures**.

### Ordinary case

The ordinary case is the supplied dataset itself. The script rebuilds `clinic.db`
from a clean state, confirms that the six rows are inserted, and runs the three
queries. The results match the expected values exactly:

| Check | Expected | Actual | Result |
|---|---|---|---|
| Total appointments | 6 | 6 | PASS |
| Attended appointments | 4 | 4 | PASS |
| No-shows | 2 | 2 | PASS |
| Cardiology waits > 30 min | V02 | V02 | PASS |
| Department counts | General 3, Cardiology 2, Pediatrics 1 | General 3, Cardiology 2, Pediatrics 1 | PASS |
| Average valid waiting time | 27.5 | 27.5 | PASS |

The CSV source was also cross-checked against the database: the row count, the
attended/no-show split and the average of the attended waiting times all agree.

### Boundary and failure case

The boundary test runs on a **temporary copy** of the database, so the deliverable
data is never changed. Two extra fictional Cardiology rows are added to the copy:

* `V99` with a waiting time of **exactly 30 minutes** - the boundary value.
* `V98` with a waiting time of **31 minutes** - just past the boundary.

Query 1 was then re-run on the copy:

| Case | Expected | Actual | Result |
|---|---|---|---|
| Wait of exactly 30 minutes | excluded from `> 30` | excluded | PASS |
| Wait of 31 minutes | included in `> 30` | included | PASS |
| `NULL` wait | never satisfies `> 30` | never returned | PASS |
| Department that does not exist | 0 rows, no error | 0 rows, no error | PASS |

This confirms that the filter uses a strict "greater than" comparison and that the
boundary value 30 is not accidentally included. After the test, the temporary copy
is deleted and `clinic.db` is rebuilt from the SQL script, so it still contains only
the six original records with the two original `NULL` no-shows.

---

## 10. What I learned

* **`WHERE` filters rows before aggregation.** Filtering and grouping are separate
  steps, and the order in which SQLite applies them changes the answer.
* **`>` is strict.** "Greater than 30" does not include 30. Boundary values deserve
  their own test.
* **`NULL` is not zero.** Treating a missing waiting time as 0 would silently lower
  the average. `NULL` keeps the meaning "no measurement exists".
* **`AVG()` and `COUNT()` treat `NULL` differently from `COUNT(*)`.** Knowing which
  one to use is the difference between "how many rows" and "how many measurements".
* **A clean rebuild is the safest test.** Dropping and recreating the table proves
  that the script works from scratch, not just on a database that was already set up.
* **SQL and pandas answer the same question differently.** Writing the case counts
  both ways helped me see that `GROUP BY` and `value_counts()` are two views of the
  same idea.

---

## 11. Conclusion

The project stores the six supplied fictional appointments in a SQLite table and
answers the three required questions with exactly three SQL queries:

* **Cardiology visits that waited more than 30 minutes:** V02 (45 minutes).
* **Scheduled appointments by department:** General 3, Cardiology 2, Pediatrics 1.
* **Average valid waiting time:** 27.5 minutes, calculated over the four attended
  visits only.

All queries were executed successfully against the supplied schema and inserts, and
the results match the expected values in the task brief. The 24-check automated test
suite passes, including the boundary test that proves a 30-minute wait is not
included in a "greater than 30 minutes" filter. The original dataset was preserved
unchanged.

The data is entirely fictional, so no medical conclusion can be drawn from it. The
project demonstrates correct SQLite syntax, careful `NULL` handling and a simple,
repeatable testing approach.
