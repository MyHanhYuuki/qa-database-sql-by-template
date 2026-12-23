# Sổ truy vấn đối soát: pagila-rental-payment

Bất biến của luồng thuê và thanh toán, truy vấn vi phạm, đối chứng âm và truy vấn kỳ vọng độc lập của hai function.

- **Bản chụp**: DS-01, SHA-256 071ee940… (schema), a88efa94… (data)
- **Engine**: PostgreSQL 18.7
- **Trạng thái**: Chốt HITL #1 (bất biến), Chốt HITL #2 (truy vấn)

Cách đọc: khối `sql` đầu tiên của mỗi mục `INV-nn` là truy vấn vi phạm, trả chỉ dòng sai, 0 dòng là đạt; fixture `neg` đọc và chạy đúng khối đó.

Bất biến mà bản chụp đã vi phạm (INV-01, INV-03, INV-04): `neg` dừng ở bước 1 khi dữ liệu có dòng vi phạm, nên câu phá không chạy được trên dữ liệu gốc. Test chạy đối chứng âm trước, trong một savepoint mà test sửa tạm các dòng vi phạm (câu sửa viết trong test, không lấy từ truy vấn vi phạm), rồi rollback savepoint và chạy `neg` trên dữ liệu của lần chạy. Nhờ vậy đối chứng âm có bản ghi đỏ, còn kết quả trên bản chụp vẫn là kết quả của dữ liệu gốc (review M-01).

## INV-01. Lượt thuê của cùng một bản đĩa không chồng thời gian

- **Nguồn**: AC-3, Q1
- **Đối tượng**: bảng `rental`
- **Đơn vị đếm**: cặp lượt thuê (`rental_id`, `other_rental_id`), mỗi cặp một lần (`b.rental_id > a.rental_id`); khoảng nửa mở `[rental_date, return_date)`, `return_date` rỗng là vô hạn
- **Trạng thái**: Đã duyệt

Truy vấn vi phạm (trả chỉ dòng sai; 0 dòng là đạt):

```sql
select a.rental_id, b.rental_id as other_rental_id, a.inventory_id
from public.rental a
join public.rental b on b.inventory_id = a.inventory_id and b.rental_id > a.rental_id
where a.rental_date < coalesce(b.return_date, 'infinity'::timestamptz)
  and b.rental_date < coalesce(a.return_date, 'infinity'::timestamptz)
```

Đối chứng âm (fixture `neg` trong giao dịch của test, rollback savepoint):

| Bước | Thao tác | Mong đợi |
|---|---|---|
| 0 | Savepoint của test: lượt sau của mỗi cặp chồng chuyển sang bản đĩa mới cùng phim, cửa hàng; thêm một cặp trả và thuê lại cùng thời điểm | Dữ liệu sửa tạm |
| 1 | Chạy truy vấn vi phạm | 0 dòng (cặp biên nửa mở không bị tính) |
| 2 | Thêm lượt thuê mở cho bản đĩa đang có lượt thuê mở, chạy lại truy vấn | Trả cặp của lượt vừa thêm |
| 3 | Rollback savepoint của câu phá, chạy lại truy vấn; rollback savepoint sửa tạm | 0 dòng |
| 4 | Chạy truy vấn trên dữ liệu của lần chạy | 0 dòng; bản chụp có 2 908 cặp (O-01) nên dự kiến đỏ, kết quả là `data-issue` |

- **TC**: TC-006
- **Kết quả gần nhất**: xem `rtm.md`

## INV-02. Mọi thanh toán tham chiếu lượt thuê, khách, nhân viên có thật

- **Nguồn**: AC-7, Q12
- **Đối tượng**: bảng `payment` (mọi phân vùng), `rental`, `customer`, `staff`
- **Đơn vị đếm**: thanh toán (`payment_id`, `payment_date`); `LEFT JOIN` tới khoá chính của từng bảng nên không nhân dòng, và giữ thanh toán không có dòng cha (DB-09)
- **Trạng thái**: Đã duyệt

Truy vấn vi phạm (trả chỉ dòng sai; 0 dòng là đạt):

```sql
select p.payment_id, p.payment_date
from public.payment p
left join public.rental r on r.rental_id = p.rental_id
left join public.customer c on c.customer_id = p.customer_id
left join public.staff s on s.staff_id = p.staff_id
where r.rental_id is null or c.customer_id is null or s.staff_id is null
```

Đối chứng âm:

| Bước | Thao tác | Mong đợi |
|---|---|---|
| 1 | Chạy truy vấn vi phạm trên dữ liệu | 0 dòng |
| 2 | Thêm thanh toán ngày 2026-01-15 UTC (phân vùng không có khoá ngoại) với `rental_id` lớn hơn mọi lượt thuê (ngoài miền dữ liệu gốc), chạy lại; lặp lại cho `customer_id`, `staff_id` (ba nhánh của điều kiện) | Mỗi lần trả đúng thanh toán vừa thêm |
| 3 | Rollback savepoint | 0 dòng |

- Câu phá dùng được vì phân vùng 2026-01 thiếu khoá ngoại (TC-015). Khi khoá ngoại được thêm, vai test không tắt được ràng buộc (không phải chủ bảng); câu phá phải đổi, vd chạy trên CSDL dùng một lần mà migration của đồ án gỡ ràng buộc; test-impl sửa qua HITL #2 thu nhỏ (review M-14).
- **TC**: TC-016
- **Kết quả gần nhất**: xem `rtm.md`

## INV-03. Khách của thanh toán là khách của lượt thuê

- **Nguồn**: AC-8, Q3
- **Đối tượng**: bảng `payment`, `rental`
- **Đơn vị đếm**: thanh toán; join nhiều-một (`payment` → `rental`), không nhân dòng
- **Trạng thái**: Đã duyệt

Truy vấn vi phạm (trả chỉ dòng sai; 0 dòng là đạt):

```sql
select p.payment_id, p.rental_id, p.customer_id, r.customer_id as rental_customer_id
from public.payment p
join public.rental r on r.rental_id = p.rental_id
where p.customer_id <> r.customer_id
```

Đối chứng âm:

| Bước | Thao tác | Mong đợi |
|---|---|---|
| 0 | Savepoint của test: khách của mọi thanh toán đặt bằng khách của lượt thuê | Dữ liệu sửa tạm |
| 1 | Chạy truy vấn vi phạm | 0 dòng |
| 2 | Đổi `customer_id` của một thanh toán sang khách khác, chạy lại | Trả đúng thanh toán đã đổi |
| 3 | Rollback hai savepoint | 0 dòng trên dữ liệu sửa tạm |
| 4 | Chạy truy vấn trên dữ liệu của lần chạy | 0 dòng; bản chụp có 5 thanh toán (O-04) nên dự kiến đỏ, kết quả là `data-issue` |

- **TC**: TC-017
- **Kết quả gần nhất**: xem `rtm.md`

## INV-04. Thanh toán không sớm hơn ngày thuê của lượt thuê

- **Nguồn**: AC-8, Q2
- **Đối tượng**: bảng `payment`, `rental`
- **Đơn vị đếm**: thanh toán; join nhiều-một
- **Trạng thái**: Đã duyệt

Truy vấn vi phạm (trả chỉ dòng sai; 0 dòng là đạt):

```sql
select p.payment_id, p.rental_id, p.payment_date, r.rental_date
from public.payment p
join public.rental r on r.rental_id = p.rental_id
where p.payment_date < r.rental_date
```

Đối chứng âm:

| Bước | Thao tác | Mong đợi |
|---|---|---|
| 0 | Savepoint của test: ngày của mọi thanh toán sớm đặt bằng ngày thuê | Dữ liệu sửa tạm |
| 1 | Chạy truy vấn vi phạm | 0 dòng |
| 2 | Đặt `payment_date` của một thanh toán sớm hơn ngày thuê một ngày, chạy lại | Trả đúng thanh toán đã đổi |
| 3 | Rollback hai savepoint | 0 dòng trên dữ liệu sửa tạm |
| 4 | Chạy truy vấn trên dữ liệu của lần chạy | 0 dòng; bản chụp có 14 665 thanh toán (O-03) nên dự kiến đỏ, kết quả là `data-issue` |

- **TC**: TC-018
- **Kết quả gần nhất**: xem `rtm.md`

## INV-05. Số tiền thanh toán không âm

- **Nguồn**: AC-6, Q8
- **Đối tượng**: bảng `payment`
- **Đơn vị đếm**: thanh toán; không join
- **Trạng thái**: Đã duyệt

Truy vấn vi phạm (trả chỉ dòng sai; 0 dòng là đạt):

```sql
select p.payment_id, p.payment_date, p.amount
from public.payment p
where p.amount < 0
```

Đối chứng âm:

| Bước | Thao tác | Mong đợi |
|---|---|---|
| 1 | Chạy truy vấn vi phạm trên dữ liệu | 0 dòng |
| 2 | Thêm thanh toán -0,01 (bản chụp không có số âm: ngoài miền dữ liệu gốc), chạy lại | Trả đúng thanh toán vừa thêm |
| 3 | Rollback savepoint | 0 dòng |

- Câu phá dùng được vì `payment` không có `CHECK` (TC-014); khi có, câu phá phải đổi như INV-02.
- **TC**: TC-019
- **Kết quả gần nhất**: xem `rtm.md`

## INV-06. Sau migration 001, hạn trả của mỗi lượt thuê bằng ngày thuê cộng số ngày thuê của phim

- **Nguồn**: AC-11, Q19
- **Đối tượng**: migration `001_rental_due_date_expand`, cột `rental.due_date`
- **Đơn vị đếm**: lượt thuê; `INNER JOIN` nhiều-một `rental` → `inventory` → `film`: mọi lượt thuê có bản đĩa và phim (khoá ngoại `NOT NULL`), nên join không bỏ dòng nào (DB-09)
- **Múi giờ**: phép cộng `interval '1 day'` trên `timestamptz` theo `TimeZone` của phiên; máy chủ và mọi phiên của đồ án dùng UTC (Q10), không có giờ mùa hè
- **Trạng thái**: Đã duyệt

Truy vấn vi phạm (trả chỉ dòng sai; 0 dòng là đạt; chạy trên CSDL dùng một lần đã áp migration):

```sql
select r.rental_id, r.rental_date, r.due_date, f.rental_duration
from public.rental r
join public.inventory i on i.inventory_id = r.inventory_id
join public.film f on f.film_id = i.film_id
where r.due_date is distinct from r.rental_date + f.rental_duration * interval '1 day'
```

Đối chứng âm:

| Bước | Thao tác | Mong đợi |
|---|---|---|
| 1 | Chạy truy vấn vi phạm sau migration lên | 0 dòng |
| 2 | Lùi `due_date` của một lượt thuê thêm một ngày, chạy lại | Trả đúng lượt thuê đã đổi |
| 3 | Rollback savepoint | 0 dòng |

- **TC**: TC-024
- **Kết quả gần nhất**: xem `rtm.md`

## Truy vấn kỳ vọng độc lập của hai function

Hai function đang test không có bất biến 0 dòng: kỳ vọng là một tập giá trị, tính bằng truy vấn trên bảng gốc, không gọi function nào của Pagila (DB-19).

`film_in_stock(phim, cửa hàng)` (AC-1, TC-001, TC-002): bản đĩa của phim ở cửa hàng không có lượt thuê mở.

```sql
select i.inventory_id
from public.inventory i
where i.film_id = %s and i.store_id = %s
  and not exists (select 1 from public.rental r where r.inventory_id = i.inventory_id and r.return_date is null)
```

`inventory_held_by_customer(bản đĩa)` (AC-2, TC-003): khách của lượt thuê mở, chỉ cho bản đĩa có tối đa một lượt mở (Q14).

```sql
select r.inventory_id, r.customer_id
from public.rental r
where r.return_date is null
  and r.inventory_id in (select inventory_id from public.rental where return_date is null group by inventory_id having count(*) = 1)
```

## Lịch sử thay đổi

| Ngày | Thay đổi | Lý do |
|---|---|---|
| 2026-12-23 | Tạo INV-01 → INV-06 và truy vấn kỳ vọng độc lập | Bước 1, 2 |
