-- Revert of 001_rental_due_date_expand.up.sql. last_update keeps the values set by the backfill (data-plan.md section 3).
DROP TRIGGER rental_fill_due_date ON public.rental;
DROP FUNCTION public.rental_fill_due_date();
ALTER TABLE public.rental DROP COLUMN due_date;
