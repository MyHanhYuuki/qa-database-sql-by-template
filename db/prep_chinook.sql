-- After loading Chinook as postgres, before marking the database as a template (db/load_snapshot.py runs this file
-- with psql -v ON_ERROR_STOP=1). Privileges are copied with the template into every run database.
REVOKE CREATE ON SCHEMA public FROM PUBLIC;
GRANT USAGE ON SCHEMA public TO qa_test;
GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA public TO qa_test;
GRANT USAGE, SELECT ON ALL SEQUENCES IN SCHEMA public TO qa_test;
