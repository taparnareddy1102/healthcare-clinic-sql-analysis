-- Entirely fictional appointments. NULL waits belong to no-shows.
CREATE TABLE clinic(VisitID TEXT PRIMARY KEY,Department TEXT,WaitMinutes REAL);
INSERT INTO clinic VALUES('V01','General',25),('V02','Cardiology',45),('V03','Pediatrics',10),('V04','Cardiology',NULL),('V05','General',30),('V06','General',NULL);
-- Write exactly three answers below.
