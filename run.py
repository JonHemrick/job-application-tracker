"""Run the lesson against a fresh, temporary SQLite database."""
import sqlite3
from contextlib import closing
from pathlib import Path


def main():
    sql = Path(__file__).with_name("lesson1.sql").read_text(encoding="utf-8")
    with closing(sqlite3.connect(":memory:")) as db:
        # Run each complete SQL statement and print any rows it returns.
        statement = ""
        for line in sql.splitlines(keepends=True):
            statement += line
            if not sqlite3.complete_statement(statement):
                continue
            cursor = db.execute(statement)
            statement = ""
            if cursor.description:
                print(" | ".join(column[0] for column in cursor.description))
                rows = cursor.fetchall()
                for row in rows:
                    print(" | ".join(map(str, row)))
                print(f"\n{len(rows)} row(s)")
        if statement.strip():
            print("Unfinished statement. Check for a missing semicolon or quote.")


if __name__ == "__main__":
    try:
        main()
    except sqlite3.Error as error:
        raise SystemExit(f"SQLite error: {error}")
