# Job application tracker

Build one feature at a time. Start with a question the dashboard needs to answer, then turn the query into a Python function, an API endpoint and a React view.

## Lesson 1 · Which applications need a response?

Open this folder in VS Code or Cursor. In its terminal, run `python run.py`. The runner uses Python's built-in SQLite library. Every run starts with fresh fictional data in memory. Nothing is saved to a database file yet.

Read `lesson1.sql` from the top. `CREATE TABLE` defines the columns. `INSERT INTO` adds four rows. The final query chooses which rows you see. Notice how Pine Labs has two applications for different roles. The ID distinguishes them.

1. Run the starter query. Which date appears first? Change `DESC` to `ASC`, save and run again. Restore `DESC` afterward.
2. Show only rows with status `Applied`. Put a `WHERE` condition between `FROM` and `ORDER BY`. For example, `WHERE company = 'Pine Labs'` filters by company. Adapt that example to filter by status.
3. Check your result. You should see Blue Ridge Tools followed by Pine Labs, with the Python Developer role. Did filtering remove any records? Remove the condition and rerun the query to investigate.

## Next steps

- Save applications in a SQLite file and use Python parameters to add a record or update its status by ID.
- Expose those operations through FastAPI, inspect JSON responses and test missing records.
- Build a React and TypeScript page that reads the API and lets you filter and edit applications.
- Add counts, a status history and a SQL join. Test the results before importing personal data.
- Add optional email suggestions for review after the manual workflow works.
