# Clinic SQL Report

**Task:** TASK-HPDA-03 - Milestone 4: Three Clinic SQL Questions
**Database:** SQLite (`clinic.db`)
**Script:** `clinic_analysis.sql`
**Data:** six fictional appointments; no real patient information

This is the SQL-focused report. The full project write-up, including the dataset
description, schema notes and reflections, is in [`REPORT.md`](REPORT.md).

---

## 1. Aim

Answer three questions about the fictional `clinic` table using exactly three SQL
queries:

1. Cardiology appointments with a waiting time above 30 minutes.
2. Number of scheduled appointments per department.
3. Average valid waiting time, ignoring no-show rows that have no waiting time.

---

## 2. Schema and data

```sql
CREATE TABLE clinic (
    VisitID     TEXT PRIMARY KEY,
    Department  TEXT,
    WaitMinutes REAL
);
```

| VisitID | Department | WaitMinutes |
|---------|------------|-------------|
| V01     | General    | 25          |
| V02     | Cardiology | 45          |
| V03     | Pediatrics | 10          |
| V04     | Cardiology | NULL        |
| V05     | General    | 30          |
| V06     | General    | NULL        |

`NULL` in `WaitMinutes` means the patient did not attend, so no waiting time exists.

---

## 3. Queries and outputs

### Query 1 - Cardiology waits above 30 minutes

```sql
SELECT VisitID, Department, WaitMinutes
FROM clinic
WHERE Department = 'Cardiology'
  AND WaitMinutes > 30
ORDER BY VisitID;
```

| VisitID | Department | WaitMinutes |
|---------|------------|-------------|
| V02     | Cardiology | 45.0        |

`NULL > 30` is never true, so the Cardiology no-show V04 is excluded automatically.
V05 (30 minutes) is excluded because the filter is strictly greater than 30.

### Query 2 - Scheduled appointments by department

```sql
SELECT Department, COUNT(*) AS ScheduledAppointments
FROM clinic
GROUP BY Department
ORDER BY ScheduledAppointments DESC, Department ASC;
```

| Department | ScheduledAppointments |
|------------|-----------------------|
| General    | 3                     |
| Cardiology | 2                     |
| Pediatrics | 1                     |

`COUNT(*)` counts all six scheduled rows, including the two no-shows.

### Query 3 - Average valid waiting minutes

```sql
SELECT AVG(WaitMinutes) AS AverageValidWaitMinutes
FROM clinic;
```

| AverageValidWaitMinutes |
|-------------------------|
| 27.5                    |

`AVG()` ignores `NULL`, so the average is (25 + 45 + 10 + 30) / 4 = 27.5 minutes
over the four attended visits.

---

## 4. NULL handling summary

| Behaviour | Detail |
|---|---|
| `AVG(WaitMinutes)` | Skips `NULL` automatically; 4 valid values used |
| `COUNT(WaitMinutes)` | Counts only rows with a value (4) |
| `COUNT(*)` | Counts all rows, including `NULL` rows (6) |
| `WaitMinutes > 30` | `NULL` comparisons are never true, so no-shows are excluded |
| No-show treatment | Stored as `NULL`, never as `0`; `0` would wrongly lower the average |

---

## 5. Verification

Executed with `sqlite3 -header -column clinic.db < clinic_analysis.sql` and with
`python3 tests/run_tests.py`. All 24 checks passed.

| Required check | Expected | Observed | Status |
|---|---|---|---|
| Schema and inserts run | 6 rows | 6 rows | PASS |
| Attended / no-show split | 4 / 2 | 4 / 2 | PASS |
| Cardiology wait > 30 min | V02 | V02 (45.0) | PASS |
| Department counts | 3 / 2 / 1 | 3 / 2 / 1 | PASS |
| Average valid wait | 27.5 | 27.5 | PASS |
| `NULL` excluded from `AVG()` | automatic | automatic | PASS |
| Boundary: 30 minutes excluded | excluded | excluded | PASS |
| Boundary: 31 minutes included | included | included | PASS |
| Original dataset unchanged | 6 original rows | 6 original rows | PASS |

Raw output: `outputs/query_results.txt`, `outputs/query_results.md`,
`outputs/test_results.txt`, `outputs/console_output.txt`.
