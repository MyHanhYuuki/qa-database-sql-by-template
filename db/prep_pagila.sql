-- After loading Pagila as postgres, before marking the database as a template (db/load_snapshot.py runs this file
-- with psql -v ON_ERROR_STOP=1). Privileges are copied with the template into every run database.
-- The Pagila dump grants ALL on schema public to PUBLIC: take CREATE back so the test role cannot add tables there.
REVOKE CREATE ON SCHEMA public FROM PUBLIC;
GRANT USAGE ON SCHEMA public TO qa_test;
-- Tables, views, the materialized view and every partition of payment
GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA public TO qa_test;
-- rental_id, payment_id and the other keys use nextval
GRANT USAGE, SELECT ON ALL SEQUENCES IN SCHEMA public TO qa_test;
GRANT EXECUTE ON ALL FUNCTIONS IN SCHEMA public TO qa_test;
-- The dump creates rental_by_category WITH NO DATA; only its owner can refresh it
REFRESH MATERIALIZED VIEW public.rental_by_category;
