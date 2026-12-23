-- BUG-01: CSDL nhận lượt thuê mở thứ hai trên cùng bản đĩa (AC-3 (b)).
-- Chạy bằng vai qa_test trên CSDL mới sao từ template pagila; mọi thay đổi rollback ở cuối.
\set ON_ERROR_STOP on
begin;
-- bản đĩa đang sẵn: không có lượt thuê mở (khác cách chọn của test: lấy mã lớn nhất)
select max(i.inventory_id) as copy_id from public.inventory i
where not exists (select 1 from public.rental r where r.inventory_id = i.inventory_id and r.return_date is null) \gset
insert into public.rental(rental_date, inventory_id, customer_id, staff_id) values ('2026-02-01 09:00+00', :copy_id, 10, 2);
-- mong đợi: lệnh dưới bị từ chối (23505 / 23P01); thực tế: ghi được
insert into public.rental(rental_date, inventory_id, customer_id, staff_id) values ('2026-02-01 09:05+00', :copy_id, 20, 2);
select inventory_id, count(*) as open_rentals from public.rental where inventory_id = :copy_id and return_date is null group by 1;
rollback;
