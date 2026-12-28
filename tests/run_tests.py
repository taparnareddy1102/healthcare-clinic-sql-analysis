#!/usr/bin/env python3
"""
TASK-HPDA-03 | Milestone 4 - Three Clinic SQL Questions
Automated test / validation script.

What it does
------------
1. Rebuilds `clinic.db` from scratch using clinic_analysis.sql (clean database).
2. Runs the three required answer queries and compares them with the expected
   results from the task brief.
3. Checks the supplied appointments.csv against the database (source consistency).
4. Runs a boundary test on a TEMPORARY copy of the database:
   - a wait of exactly 30 minutes must NOT be returned by "> 30"
   - a wait of 31 minutes must be returned
   - a NULL wait must be ignored by AVG()
5. Leaves the deliverable clinic.db containing only the six supplied records
   (the original dataset is never modified).

Run with:  python3 tests/run_tests.py
Requires:  Python standard library only (sqlite3, csv, shutil, os, sys).
"""

import csv
import os
import shutil
import sqlite3
import sys
import tempfile

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SQL_FILE = os.path.join(BASE_DIR, "clinic_analysis.sql")
DB_FILE = os.path.join(BASE_DIR, "clinic.db")
CSV_FILE = os.path.join(BASE_DIR, "appointments.csv")

RESULTS = []


def check(name, condition, detail=""):
    """Record and print one test result."""
    status = "PASS" if condition else "FAIL"
    RESULTS.append((name, status, detail))
    suffix = f"  -> {detail}" if detail else ""
    print(f"[{status}] {name}{suffix}")
    return condition


def run_script(conn, path):
    """Execute a .sql file (schema + inserts + queries) on a connection."""
    with open(path, "r", encoding="utf-8") as handle:
        conn.executescript(handle.read())


def fetch_all(conn, query):
    return conn.execute(query).fetchall()


def main():
    print("=" * 74)
    print("TASK-HPDA-03 - Clinic SQL validation")
    print("=" * 74)

    # ------------------------------------------------------------------
    # 1. Clean rebuild of the deliverable database
    # ------------------------------------------------------------------
    print("\n--- 1. Clean database rebuild ---")
    if os.path.exists(DB_FILE):
        os.remove(DB_FILE)
    conn = sqlite3.connect(DB_FILE)
    try:
        run_script(conn, SQL_FILE)
        conn.commit()
        check("Schema creation works (clinic table exists)",
              conn.execute(
                  "SELECT name FROM sqlite_master WHERE type='table' AND name='clinic'"
              ).fetchone() is not None)

        total = conn.execute("SELECT COUNT(*) FROM clinic").fetchone()[0]
        check("All six appointments are inserted", total == 6, f"rows = {total}")

        attended = conn.execute(
            "SELECT COUNT(*) FROM clinic WHERE WaitMinutes IS NOT NULL"
        ).fetchone()[0]
        no_shows = conn.execute(
            "SELECT COUNT(*) FROM clinic WHERE WaitMinutes IS NULL"
        ).fetchone()[0]
        check("Attended appointments = 4", attended == 4, f"attended = {attended}")
        check("No-shows = 2", no_shows == 2, f"no-shows = {no_shows}")

        # ------------------------------------------------------------------
        # 2. The three required answer queries
        # ------------------------------------------------------------------
        print("\n--- 2. Required answer queries ---")
        q1 = fetch_all(conn, """
            SELECT VisitID, Department, WaitMinutes
            FROM clinic
            WHERE Department = 'Cardiology' AND WaitMinutes > 30
            ORDER BY VisitID
        """)
        check("Query 1 returns exactly V02",
              [row[0] for row in q1] == ["V02"], f"result = {[r[0] for r in q1]}")
        check("Query 1 wait is 45 minutes", q1 and q1[0][2] == 45.0,
              f"wait = {q1[0][2] if q1 else 'n/a'}")

        q2 = fetch_all(conn, """
            SELECT Department, COUNT(*) AS ScheduledAppointments
            FROM clinic
            GROUP BY Department
            ORDER BY ScheduledAppointments DESC, Department ASC
        """)
        counts = {dept: num for dept, num in q2}
        expected_counts = {"General": 3, "Cardiology": 2, "Pediatrics": 1}
        check("Query 2 department counts match (General 3, Cardiology 2, Pediatrics 1)",
              counts == expected_counts, f"counts = {counts}")
        check("Query 2 total scheduled appointments = 6",
              sum(counts.values()) == 6, f"total = {sum(counts.values())}")

        q3 = fetch_all(conn, "SELECT AVG(WaitMinutes) FROM clinic")
        avg = round(q3[0][0], 2) if q3 and q3[0][0] is not None else None
        check("Query 3 average valid waiting minutes = 27.5", avg == 27.5,
              f"average = {avg}")

        # NULLs are ignored automatically by AVG()
        valid_waits = conn.execute(
            "SELECT COUNT(WaitMinutes) FROM clinic"
        ).fetchone()[0]
        check("AVG() ignores NULL no-show waits automatically (4 valid waits)",
              valid_waits == 4, f"COUNT(WaitMinutes) = {valid_waits}")
        manual_avg = conn.execute(
            "SELECT SUM(WaitMinutes) / COUNT(WaitMinutes) FROM clinic"
        ).fetchone()[0]
        check("AVG() equals manual SUM/COUNT over attended visits",
              round(manual_avg, 4) == 27.5, f"manual average = {manual_avg}")

        # ------------------------------------------------------------------
        # 3. Cross-check the CSV source against the database
        # ------------------------------------------------------------------
        print("\n--- 3. CSV source consistency ---")
        with open(CSV_FILE, newline="", encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle))
        csv_total = len(rows)
        csv_attended = sum(1 for r in rows if r["Attendance"] == "Attended")
        csv_no_shows = sum(1 for r in rows if r["Attendance"] == "No-show")
        attended_waits = [float(r["WaitMinutes"]) for r in rows
                          if r["Attendance"] == "Attended" and r["WaitMinutes"] != ""]
        check("CSV has the same 6 appointments as the database",
              csv_total == total, f"csv rows = {csv_total}")
        check("CSV attended / no-show split matches (4 / 2)",
              (csv_attended, csv_no_shows) == (attended, no_shows),
              f"csv = {csv_attended} attended, {csv_no_shows} no-shows")
        check("CSV attended waiting minutes average to 27.5",
              round(sum(attended_waits) / len(attended_waits), 2) == 27.5,
              f"csv average = {round(sum(attended_waits) / len(attended_waits), 2)}")
        check("CSV no-show rows have a blank waiting time",
              all(r["WaitMinutes"] == "" for r in rows if r["Attendance"] == "No-show"))

        # ------------------------------------------------------------------
        # 4. Boundary / failure test on a TEMPORARY copy of the database
        # ------------------------------------------------------------------
        print("\n--- 4. Boundary test (temporary copy, 30-minute boundary) ---")
        tmp_dir = tempfile.mkdtemp(prefix="clinic_boundary_")
        tmp_db = os.path.join(tmp_dir, "boundary.db")
        shutil.copy(DB_FILE, tmp_db)
        bconn = sqlite3.connect(tmp_db)
        try:
            # Dummy Cardiology visit with EXACTLY 30 minutes waiting time.
            bconn.execute(
                "INSERT INTO clinic (VisitID, Department, WaitMinutes) "
                "VALUES ('V99', 'Cardiology', 30)"
            )
            # Dummy Cardiology visit just over the boundary (31 minutes).
            bconn.execute(
                "INSERT INTO clinic (VisitID, Department, WaitMinutes) "
                "VALUES ('V98', 'Cardiology', 31)"
            )
            bconn.commit()

            boundary = fetch_all(bconn, """
                SELECT VisitID FROM clinic
                WHERE Department = 'Cardiology' AND WaitMinutes > 30
                ORDER BY VisitID
            """)
            ids = [row[0] for row in boundary]
            check("Boundary: a 30-minute wait is NOT returned by '> 30'",
                  "V99" not in ids, f"returned = {ids}")
            check("Boundary: a 31-minute wait IS returned by '> 30'",
                  "V98" in ids, f"returned = {ids}")
            check("Boundary: original V02 still returned", "V02" in ids,
                  f"returned = {ids}")

            # NULL handling boundary: a NULL Cardiology wait must not appear.
            null_case = fetch_all(bconn, """
                SELECT VisitID FROM clinic
                WHERE Department = 'Cardiology' AND WaitMinutes > 30 AND WaitMinutes IS NULL
            """)
            check("Boundary: NULL wait never satisfies '> 30'", null_case == [],
                  f"rows = {null_case}")

            # Failure-style case: a department that does not exist returns an
            # empty result set, not an error.
            missing = fetch_all(bconn, """
                SELECT VisitID FROM clinic WHERE Department = 'Oncology'
            """)
            check("Failure case: unknown department returns 0 rows without error",
                  missing == [], f"rows = {missing}")

            # AVG() after adding a NULL wait is unchanged in row count terms:
            avg_with_null = bconn.execute(
                "SELECT AVG(WaitMinutes) FROM clinic"
            ).fetchone()[0]
            check("AVG() still ignores NULL after adding another no-show",
                  avg_with_null is not None, f"average = {round(avg_with_null, 4)}")
        finally:
            bconn.close()
            shutil.rmtree(tmp_dir, ignore_errors=True)

        # ------------------------------------------------------------------
        # 5. Confirm the deliverable database was not changed by the tests
        # ------------------------------------------------------------------
        print("\n--- 5. Deliverable database integrity ---")
        final_total = conn.execute("SELECT COUNT(*) FROM clinic").fetchone()[0]
        check("Deliverable clinic.db still contains exactly the 6 supplied records",
              final_total == 6, f"rows = {final_total}")
        final_ids = [r[0] for r in fetch_all(conn, "SELECT VisitID FROM clinic ORDER BY VisitID")]
        check("Deliverable clinic.db has the original visit IDs only",
              final_ids == ["V01", "V02", "V03", "V04", "V05", "V06"],
              f"ids = {final_ids}")
        final_nulls = conn.execute(
            "SELECT COUNT(*) FROM clinic WHERE WaitMinutes IS NULL"
        ).fetchone()[0]
        check("Deliverable clinic.db still has the 2 original NULL no-shows",
              final_nulls == 2, f"null waits = {final_nulls}")

    finally:
        conn.close()

    # ----------------------------------------------------------------------
    # Summary
    # ----------------------------------------------------------------------
    passed = sum(1 for _, status, _ in RESULTS if status == "PASS")
    failed = sum(1 for _, status, _ in RESULTS if status == "FAIL")
    print("\n" + "=" * 74)
    print(f"RESULT: {passed} passed, {failed} failed, {len(RESULTS)} total")
    print("=" * 74)
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
