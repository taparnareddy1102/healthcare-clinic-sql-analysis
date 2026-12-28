# Query output tables — TASK-HPDA-03

Produced by executing `clinic_analysis.sql` against a clean `clinic.db`:

```bash
sqlite3 -header -column clinic.db < clinic_analysis.sql
```

Raw terminal capture: `outputs/query_results.txt`
Automated validation: `outputs/test_results.txt`

---

## Query 1 — Cardiology appointments with waiting time greater than 30 minutes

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

**Rows returned: 1** (V02). The Cardiology no-show V04 (NULL wait) is excluded
automatically because `NULL > 30` is not true.

---

## Query 2 — Scheduled appointments counted by department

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

**Total scheduled appointments: 6** (includes the 2 no-shows, which are still
scheduled visits).

---

## Query 3 — Average valid waiting minutes (NULL no-show waits excluded)

```sql
SELECT AVG(WaitMinutes) AS AverageValidWaitMinutes
FROM clinic;
```

| AverageValidWaitMinutes |
|-------------------------|
| 27.5                    |

**Valid waits used: 4** — (25 + 45 + 10 + 30) / 4 = 27.5 minutes.
`AVG()` ignores the two NULL no-show waits automatically.

---

## Source data (for reference — not an answer query)

| VisitID | Department | WaitMinutes | Note    |
|---------|------------|-------------|---------|
| V01     | General    | 25.0        | attended|
| V02     | Cardiology | 45.0        | attended|
| V03     | Pediatrics | 10.0        | attended|
| V04     | Cardiology | NULL        | no-show |
| V05     | General    | 30.0        | attended|
| V06     | General    | NULL        | no-show |
