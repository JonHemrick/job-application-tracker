-- Each row represents one job application. These are fictional examples.
CREATE TABLE applications (
    id INTEGER PRIMARY KEY,
    company TEXT NOT NULL,
    role TEXT NOT NULL,
    status TEXT NOT NULL,
    applied_on TEXT NOT NULL
);

INSERT INTO applications (company, role, status, applied_on) VALUES
    ('Pine Labs', 'Python Developer', 'Applied', '2026-12-08'),
    ('Oak Robotics', 'Embedded Engineer', 'Interview', '2026-12-10'),
    ('Pine Labs', 'Data Engineer', 'Rejected', '2026-12-11'),
    ('Blue Ridge Tools', 'Software Engineer', 'Applied', '2026-12-14'),
    ('Google', 'AI Engineer', 'Interview', '2026-12-15');

-- Which applications are still waiting for a response?
-- Edit only the query below. Keep the semicolon at the end.
UPDATE applications
SET status = 'Interview'
WHERE id = 1;

SELECT *
FROM applications
ORDER BY id ASC;

