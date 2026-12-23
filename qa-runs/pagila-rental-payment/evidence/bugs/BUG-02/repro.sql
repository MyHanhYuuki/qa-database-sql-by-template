-- BUG-02: thanh toán mồ côi ghi được ở các phân vùng không có khoá ngoại (AC-7).
\set ON_ERROR_STOP off
\set VERBOSITY verbose
select version() as server, current_database() as database, current_user as role;
-- số phân vùng có và không có khoá ngoại; bảng cha
select count(*) as partitions,
       count(*) filter (where exists (select 1 from pg_constraint c where c.conrelid = i.inhrelid and c.contype = 'f')) as with_fk
from pg_inherits i where i.inhparent = 'public.payment'::regclass;
select count(*) as parent_fks from pg_constraint where conrelid = 'public.payment'::regclass and contype = 'f';
select max(rental_id) + 5000 as missing_rental, max(customer_id) + 5000 as missing_customer from public.rental \gset
begin;
-- 2022-04 (có khoá ngoại): bị từ chối 23503 như mong đợi
insert into public.payment(customer_id, staff_id, rental_id, amount, payment_date) values (10, 2, :missing_rental, 2.99, '2022-04-10 12:00+00');
rollback;
begin;
-- 2025-11 (không có khoá ngoại): mong đợi 23503; thực tế: ghi được (lượt thuê không có, rồi khách không có)
insert into public.payment(customer_id, staff_id, rental_id, amount, payment_date) values (10, 2, :missing_rental, 2.99, '2025-11-10 12:00+00')
returning tableoid::regclass as partition, rental_id, customer_id;
insert into public.payment(customer_id, staff_id, rental_id, amount, payment_date) values (:missing_customer, 2, 100, 2.99, '2025-11-10 12:00+00')
returning tableoid::regclass as partition, rental_id, customer_id;
rollback;
