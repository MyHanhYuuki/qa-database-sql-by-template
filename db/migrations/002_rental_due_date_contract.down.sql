-- Revert of 002_rental_due_date_contract.up.sql: back to the expand phase (nullable column, trigger for old writers).
ALTER TABLE public.rental ALTER COLUMN due_date DROP NOT NULL;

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
