import sqlite3

def initialize_database():
    connection = sqlite3.connect("applications.db")

    connection.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY,
            company TEXT NOT NULL,
            role TEXT NOT NULL,
            status TEXT NOT NULL,
            applied_on TEXT NOT NULL
        );
    """)

    connection.commit()
    connection.close()

def add_application(company, role, status, applied_on):
    connection = sqlite3.connect("applications.db")

    connection.execute("""
        INSERT INTO applications (company, role, status, applied_on)
        VALUES (?, ?, ?, ?);
    """, (company, role, status, applied_on))

    connection.commit()
    connection.close()

def get_applications():
    connection = sqlite3.connect("applications.db")
    connection.row_factory = sqlite3.Row
    cursor = connection.execute("""
    SELECT * FROM applications
    ORDER BY applied_on DESC;
    """)
    applications = cursor.fetchall()
    connection.close()
    return [dict(row) for row in applications]

def update_status(application_id, new_status):
    connection = sqlite3.connect("applications.db")

    cursor = connection.execute("""
        UPDATE applications
        SET status = ?
        WHERE id = ?;
    """, (new_status, application_id))

    connection.commit()
    connection.close()

    return cursor.rowcount


if __name__ == "__main__":
    initialize_database()
    applications = get_applications()
    print(applications)

    # Example already saved. Uncommenting this inserts another row on each run.
    # add_application("Google", "AI Engineer", "Applied", "2026-12-15")
