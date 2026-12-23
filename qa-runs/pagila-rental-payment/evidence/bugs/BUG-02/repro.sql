-- BUG-02: thanh toán mồ côi ghi được ở các phân vùng không có khoá ngoại (AC-7).
\set ON_ERROR_STOP off
begin;
-- phân vùng có và không có khoá ngoại
select c.conrelid::regclass as partition, count(*) as fks from pg_constraint c
where c.contype = 'f' and c.conrelid::regclass::text like 'payment_p%' group by 1 order by 1;
select max(rental_id) + 5000 as missing_rental from public.rental \gset
-- 2022-04 (có khoá ngoại): bị từ chối 23503 như mong đợi
insert into public.payment(customer_id, staff_id, rental_id, amount, payment_date) values (10, 2, :missing_rental, 2.99, '2022-04-10 12:00+00');
rollback;
begin;
-- 2025-11 (không có khoá ngoại): mong đợi 23503; thực tế: ghi được
insert into public.payment(customer_id, staff_id, rental_id, amount, payment_date) values (10, 2, :missing_rental, 2.99, '2025-11-10 12:00+00')
returning tableoid::regclass as partition, rental_id;
rollback;
