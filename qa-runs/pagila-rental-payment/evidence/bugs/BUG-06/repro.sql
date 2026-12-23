-- BUG-06 (chất lượng dữ liệu): thanh toán ghi cho khách khác khách của lượt thuê (AC-8, INV-03). Chỉ đọc.
\set VERBOSITY verbose
select version() as server, current_database() as database, current_user as role;
select count(*) as mismatched, count(distinct p.rental_id) as rentals
from public.rental r join public.payment p using (rental_id) where p.customer_id is distinct from r.customer_id;
select p.payment_id, p.rental_id, p.customer_id as payment_customer, r.customer_id as rental_customer, p.amount
from public.rental r join public.payment p using (rental_id) where p.customer_id is distinct from r.customer_id order by 1;
