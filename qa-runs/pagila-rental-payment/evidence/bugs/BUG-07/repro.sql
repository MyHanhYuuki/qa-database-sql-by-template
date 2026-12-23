-- BUG-07 (chất lượng dữ liệu): thanh toán sớm hơn ngày thuê (AC-8, INV-04). Chỉ đọc.
\set VERBOSITY verbose
select version() as server, current_database() as database, current_user as role;
select count(*) as early_payments, min(r.rental_date - p.payment_date) as least_early, max(r.rental_date - p.payment_date) as most_early
from public.payment p join public.rental r using (rental_id) where r.rental_date > p.payment_date;
select p.payment_id, p.rental_id, p.payment_date, r.rental_date
from public.payment p join public.rental r using (rental_id) where r.rental_date > p.payment_date order by 1 limit 3;
