-- BUG-03: thanh toán từ 2026-08-01 UTC (gồm ngày hiện tại) bị từ chối vì không có phân vùng (AC-5).
\set ON_ERROR_STOP off
begin;
select max(pg_get_expr(c.relpartbound, c.oid)) as last_partition_bound from pg_inherits i join pg_class c on c.oid = i.inhrelid
where i.inhparent = 'public.payment'::regclass;
-- mong đợi: ghi được; thực tế: 23514 no partition of relation "payment" found for row
insert into public.payment(customer_id, staff_id, rental_id, amount, payment_date) values (10, 2, 100, 2.99, '2026-08-01 00:00+00');
rollback;
begin;
insert into public.payment(customer_id, staff_id, rental_id, amount, payment_date) values (10, 2, 100, 2.99, now());
rollback;
