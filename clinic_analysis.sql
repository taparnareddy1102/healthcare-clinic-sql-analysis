-- ============================================================================
-- TASK-HPDA-03 | Milestone 4 - Three Clinic SQL Questions
-- File        : clinic_analysis.sql
-- Domain      : Healthcare Data Analytics (100% fictional / synthetic data)
-- Database    : SQLite
-- Description : Rebuilds the fictional `clinic` table from a clean database
--               and answers the three required questions.
--               This file contains EXACTLY THREE final answer queries
--               (Query 1, Query 2 and Query 3 in PART B).
-- Run with    : sqlite3 clinic.db < clinic_analysis.sql
-- ============================================================================


-- ============================================================================
-- PART A - DATABASE SETUP (schema + supplied fictional records)
-- ----------------------------------------------------------------------------
-- The starter script practice.sql supplied this exact schema and these exact
-- six rows. PART A is setup only; it is not an answer query.
-- NULL WaitMinutes means the patient did not attend (a "no-show"), so no
-- waiting time was recorded.
-- ============================================================================

DROP TABLE IF EXISTS clinic;

CREATE TABLE clinic (
    VisitID     TEXT PRIMARY KEY,   -- unique visit identifier (V01 ... V06)
    Department  TEXT,               -- clinic department
    WaitMinutes REAL                -- waiting minutes; NULL = no-show
);

INSERT INTO clinic (VisitID, Department, WaitMinutes) VALUES
    ('V01', 'General',    25),      -- attended
    ('V02', 'Cardiology', 45),      -- attended
    ('V03', 'Pediatrics', 10),      -- attended
    ('V04', 'Cardiology', NULL),    -- no-show, no waiting time recorded
    ('V05', 'General',    30),      -- attended
    ('V06', 'General',    NULL);    -- no-show, no waiting time recorded


-- ============================================================================
-- PART B - THE THREE REQUIRED ANSWER QUERIES
-- ============================================================================


-- ----------------------------------------------------------------------------
-- QUERY 1 - Cardiology appointments with a waiting time greater than 30 minutes
-- ----------------------------------------------------------------------------
-- We filter on Department = 'Cardiology' and WaitMinutes > 30.
-- The comparison is strictly "greater than", so a wait of exactly 30 minutes
-- is NOT included. SQLite also skips NULL waits automatically, because any
-- comparison with NULL evaluates to NULL (not true); this correctly removes
-- the Cardiology no-show V04 from the result.
-- Expected answer: V02 (45 minutes).
-- ----------------------------------------------------------------------------
SELECT
    VisitID,
    Department,
    WaitMinutes
FROM clinic
WHERE Department = 'Cardiology'
  AND WaitMinutes > 30
ORDER BY VisitID;


-- ----------------------------------------------------------------------------
-- QUERY 2 - Count of scheduled appointments by department
-- ----------------------------------------------------------------------------
-- COUNT(*) counts every scheduled appointment row, including no-shows, because
-- a no-show is still a scheduled visit. GROUP BY Department produces one row
-- per department. ORDER BY count (descending) then department name makes the
-- output stable and easy to read.
-- Expected answer: General = 3, Cardiology = 2, Pediatrics = 1 (total 6).
-- ----------------------------------------------------------------------------
SELECT
    Department,
    COUNT(*) AS ScheduledAppointments
FROM clinic
GROUP BY Department
ORDER BY ScheduledAppointments DESC, Department ASC;


-- ----------------------------------------------------------------------------
-- QUERY 3 - Average valid waiting minutes (NULL no-show waits excluded)
-- ----------------------------------------------------------------------------
-- AVG() in SQLite automatically ignores NULL values, so the two no-show rows
-- (V04 and V06) do not distort the average. The average is therefore taken
-- over the four attended visits only: (25 + 45 + 10 + 30) / 4 = 27.5 minutes.
-- Expected answer: 27.5 minutes.
-- ----------------------------------------------------------------------------
SELECT
    AVG(WaitMinutes) AS AverageValidWaitMinutes
FROM clinic;
