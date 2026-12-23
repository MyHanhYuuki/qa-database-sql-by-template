-- Bước 1: độ lớn của các số bất thường, để viết câu hỏi cho người duyệt (không dùng làm oracle)
select width_bucket(extract(epoch from (r.rental_date - p.payment_date)) / 86400, 0, 400, 8) as bucket_50_days, count(*) as payments, min(r.rental_date - p.payment_date), max(r.rental_date - p.payment_date) from payment p join rental r on r.rental_id = p.rental_id where p.payment_date < r.rental_date group by 1 order by 1;
select p.payment_id, p.rental_id, p.customer_id as pay_customer, r.customer_id as rental_customer, p.amount from payment p join rental r on r.rental_id = p.rental_id where p.customer_id <> r.customer_id order by 1;
select r.rental_id, r.inventory_id, r.rental_date, r.return_date from rental r where r.inventory_id in (select inventory_id from rental where return_date is null group by 1 having count(*) > 1) and r.return_date is null order by 2, 3;
select count(*) filter (where return_date is null and rental_date < now() - interval '30 days') as open_older_30d, count(*) filter (where return_date is null) as open_total from rental;
select rental_id, count(*) as payments, sum(amount) from payment group by 1 having count(*) > 1;
select min(rental_duration), max(rental_duration), min(rental_rate), max(rental_rate) from film;
select count(*) as last_update_before_rental from rental where last_update < rental_date;
select has_table_privilege('rental', 'TRUNCATE') as can_truncate_rental, has_table_privilege('payment', 'INSERT') as can_insert_payment, has_table_privilege('payment_p2026_01', 'INSERT') as can_insert_partition, has_function_privilege('film_in_stock(integer,integer)', 'EXECUTE') as can_exec;
select relname, relkind from pg_class where relname in ('payment', 'payment_p2026_07') ;
