-- Expand phase of the due date of a rental (AC-11). Old writers do not know the column: the column is nullable and a
-- BEFORE INSERT trigger fills it from the film rental duration when a writer leaves it empty.
-- The backfill UPDATE fires the trigger last_updated of rental: every row gets a new last_update, and the down
-- migration cannot give the old values back (rule in qa-runs/pagila-rental-payment/data-plan.md section 3).
ALTER TABLE public.rental ADD COLUMN due_date timestamptz;

CREATE FUNCTION public.rental_fill_due_date() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
    IF NEW.due_date IS NULL THEN
        SELECT NEW.rental_date + f.rental_duration * interval '1 day' INTO NEW.due_date
        FROM public.inventory i
        JOIN public.film f ON f.film_id = i.film_id
        WHERE i.inventory_id = NEW.inventory_id;
    END IF;
    RETURN NEW;
END $$;

CREATE TRIGGER rental_fill_due_date BEFORE INSERT ON public.rental
    FOR EACH ROW EXECUTE FUNCTION public.rental_fill_due_date();

UPDATE public.rental r
SET due_date = r.rental_date + f.rental_duration * interval '1 day'
FROM public.inventory i
JOIN public.film f ON f.film_id = i.film_id
WHERE i.inventory_id = r.inventory_id AND r.due_date IS NULL;
