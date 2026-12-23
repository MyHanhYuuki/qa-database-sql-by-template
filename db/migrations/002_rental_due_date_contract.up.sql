-- Contract phase (AC-11): every writer sets due_date, so the column becomes mandatory and the compatibility trigger
-- for old writers goes away. An old writer that leaves due_date empty is now refused (23502).
DROP TRIGGER rental_fill_due_date ON public.rental;
DROP FUNCTION public.rental_fill_due_date();
ALTER TABLE public.rental ALTER COLUMN due_date SET NOT NULL;
