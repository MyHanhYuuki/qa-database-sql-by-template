-- BUG-04: số tiền âm được ghi vào payment (AC-6).
\set ON_ERROR_STOP on
begin;
-- mong đợi: bị từ chối (CHECK amount >= 0); thực tế: ghi được
insert into public.payment(customer_id, staff_id, rental_id, amount, payment_date) values (10, 2, 100, -5.00, '2025-06-10 12:00+00')
returning payment_id, amount;
select count(*) as negative_payments from public.payment where amount < 0;
rollback;
