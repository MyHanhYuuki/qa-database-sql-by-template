-- BUG-05 (chất lượng dữ liệu): lượt thuê của cùng bản đĩa chồng thời gian trong bản chụp DS-01 (AC-3 (a), INV-01).
-- Chỉ đọc. Cách đếm khác truy vấn của casebook: dùng tstzrange và toán tử &&.
\set VERBOSITY verbose
select version() as server, current_database() as database, current_user as role;
select count(*) as overlapping_pairs
from public.rental a join public.rental b on b.inventory_id = a.inventory_id and b.rental_id > a.rental_id
where tstzrange(a.rental_date, a.return_date, '[)') && tstzrange(b.rental_date, b.return_date, '[)');
select count(*) as copies_with_two_open from (
  select inventory_id from public.rental where return_date is null group by 1 having count(*) > 1) x;
select a.rental_id, b.rental_id as other_rental_id, a.inventory_id
from public.rental a join public.rental b on b.inventory_id = a.inventory_id and b.rental_id > a.rental_id
where tstzrange(a.rental_date, a.return_date, '[)') && tstzrange(b.rental_date, b.return_date, '[)')
order by 1 limit 3;
select inventory_id, count(*) as open_rentals from public.rental where return_date is null group by 1 having count(*) > 1 order by 1;
