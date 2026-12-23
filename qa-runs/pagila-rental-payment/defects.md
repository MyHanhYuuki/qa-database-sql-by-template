# Bug report: pagila-rental-payment

Bug của luồng thuê và thanh toán, tìm ở lần chạy chính thức `run-20261223T114604Z` và duyệt ở HITL #3 (`triage.md` mục 3).

- **Engine**: PostgreSQL 18.7 (Debian 18.7-1.pgdg13+5), ảnh `pgvector/pgvector@sha256:63e9cea0…3d2d`
- **Bản chụp**: DS-01 Pagila commit `6ea53f8`, SHA-256 `071ee940…` (schema), `a88efa94…` (data)
- **Mức cô lập**: READ COMMITTED (mặc định) trừ khi ghi khác
- **Tái hiện**: mỗi bug có `evidence/bugs/BUG-xx/repro.sql` viết tay, khác code test (cách chọn dữ liệu, giá trị, cách đếm khác); chạy 2 lần trên CSDL mới sao từ template `pagila`, bằng vai `qa_test`, psql qua TCP; kết quả ở `repro-output.txt` cùng thư mục
- **Lưu ý**: Pagila không có đặc tả nghiệp vụ. Mỗi bug là lệch so với ticket mô phỏng của đồ án (`requirement/requirement.md`), không phải lỗi được tác giả Pagila công nhận; đồ án không báo ngược về dự án gốc.

## Bug

| Mã | Tiêu đề | Loại | Severity | Priority | Trạng thái | AC | TC |
|---|---|---|---|---|---|---|---|
| BUG-01 | CSDL nhận lượt thuê mở thứ hai trên cùng bản đĩa | Sản phẩm (ràng buộc thiếu) | High | P1 | Deferred | AC-3 (b) | TC-005, TC-007 |
| BUG-02 | 49/55 phân vùng `payment` thiếu khoá ngoại: thanh toán mồ côi được ghi | Sản phẩm (ràng buộc thiếu) | High | P1 | Deferred | AC-7 | TC-015 |
| BUG-03 | Không có phân vùng `payment` từ 2026-08-01 UTC: thanh toán ở ngày hiện tại bị từ chối | Sản phẩm (vận hành phân vùng) | High | P1 | Deferred | AC-5 | TC-013 |
| BUG-04 | `payment.amount` nhận số âm | Sản phẩm (ràng buộc thiếu) | High | P1 | Deferred | AC-6 | TC-014 |
| BUG-05 | Bản chụp có 2 908 cặp lượt thuê chồng thời gian trên cùng bản đĩa | Chất lượng dữ liệu | Medium | P3 | Deferred | AC-3 (a) | TC-006 |
| BUG-06 | Bản chụp có 5 thanh toán ghi cho khách khác khách của lượt thuê | Chất lượng dữ liệu | Medium | P3 | Deferred | AC-8 | TC-017 |
| BUG-07 | Bản chụp có 14 665 thanh toán sớm hơn ngày thuê | Chất lượng dữ liệu | Medium | P3 | Deferred | AC-8 | TC-018 |

`Deferred`: dữ liệu mẫu không có đội sửa (pipeline mục 9); test của bug giữ đỏ ở mọi lần chạy, CI so lần nháp với lần chính thức nên không cần nới test.

## BUG-01. CSDL nhận lượt thuê mở thứ hai trên cùng bản đĩa

- **Mong đợi** (AC-3 (b), Q1): lượt thuê mở thứ hai trên bản đĩa đang có lượt mở bị từ chối (`23505` hay `23P01`), kể cả khi hai phiên ghi đồng thời.
- **Thực tế**: ghi được. Bảng `rental` không có ràng buộc nào trên (`inventory_id`) cho lượt mở; chỉ mục duy nhất sẵn có là (`rental_date`, `inventory_id`, `customer_id`), khác khách hay khác giờ là qua.
- **Tái hiện**: `repro.sql`: bản đĩa sẵn có mã lớn nhất, hai lượt mở cho khách 10 và 20: `open_rentals = 2` (2/2 lần).
- **Đồng thời** (TC-007, READ COMMITTED, N = 20): A và B cùng thấy `inventory_in_stock` đúng, cùng commit: 0/20 lần đúng một lượt mở. Ở SERIALIZABLE (TC-008) phiên sau nhận `40001` 20/20, nên ứng dụng chạy ở mức đó tránh được, nhưng AC-3 (b) đòi CSDL chặn ở mọi mức.
- **Trước / sau** (trong giao dịch, rollback): lượt mở của bản đĩa 0 → 2.
- **Gợi ý sửa** (không làm, ngoài phạm vi): chỉ mục duy nhất một phần `unique (inventory_id) where return_date is null`; dữ liệu đã có 3 bản đĩa hai lượt mở (BUG-05) phải xử lý trước.

## BUG-02. 49/55 phân vùng `payment` thiếu khoá ngoại

- **Mong đợi** (AC-7, Q12): thanh toán tham chiếu lượt thuê, khách, nhân viên không tồn tại bị từ chối `23503` ở mọi phân vùng.
- **Thực tế**: chỉ 6 phân vùng `payment_p2022_01` → `payment_p2022_06` có khoá ngoại; bảng cha và 49 phân vùng còn lại không có. Thanh toán với `rental_id`, `customer_id` hay `staff_id` không tồn tại vào phân vùng từ 2022-07 được ghi.
- **Tái hiện**: `repro.sql`: cùng thanh toán mồ côi, ngày 2022-04-10 bị từ chối `23503`, ngày 2025-11-10 ghi được vào `payment_p2025_11` (2/2 lần).
- **Gợi ý sửa**: khoá ngoại trên bảng cha (PostgreSQL hỗ trợ khoá ngoại từ bảng phân vùng), để mọi phân vùng kế thừa.

## BUG-03. Không có phân vùng `payment` từ 2026-08-01 UTC

- **Mong đợi** (AC-5, Q11, Q23): thanh toán ghi được tới ngày hiện tại; phân vùng của tháng có trước khi tháng bắt đầu.
- **Thực tế**: phân vùng cuối là `[2026-07-01, 2026-08-01)`, không có phân vùng mặc định; thanh toán `2026-08-01 00:00 UTC` và `now()` (2026-12-23) bị từ chối `23514` "no partition of relation "payment" found for row".
- **Tái hiện**: `repro.sql` (2/2 lần). Kết quả phụ thuộc ngày chạy: trước 2026-08-01 ca `now()` sẽ ghi được; ca `2026-08-01` thì luôn đỏ.
- **Gợi ý sửa**: tạo phân vùng tháng trước kỳ (việc định kỳ), hay phân vùng mặc định kèm giám sát.

## BUG-04. `payment.amount` nhận số âm

- **Mong đợi** (AC-6, Q8): số âm bị từ chối.
- **Thực tế**: `amount numeric(5,2)` không có `CHECK`; -0,01 (TC-014) và -5,00 (`repro.sql`) được ghi. Biên trên đúng: 1000,00 và 999,995 bị từ chối `22003`; làm tròn đúng (1,005 → 1,01; -0,004 → 0,00).
- **Tái hiện**: `repro.sql` (2/2 lần): `negative_payments = 1` trong giao dịch.
- **Gợi ý sửa**: `check (amount >= 0)` trên bảng cha.

## BUG-05. Lượt thuê chồng thời gian trong bản chụp

- **Mong đợi** (AC-3 (a), INV-01): khoảng `[rental_date, return_date)` của cùng bản đĩa không chồng.
- **Thực tế**: 2 908 cặp chồng; 3 bản đĩa (1358, 1435, 2408) có hai lượt mở, lượt cũ từ 2022-02-14.
- **Tái hiện**: `repro.sql` đếm bằng `tstzrange … &&` (cách khác truy vấn của `casebook.md`): 2 908 cặp, 3 bản đĩa (2/2 lần).
- **Hệ quả**: `inventory_held_by_customer` trả một khách bất kỳ cho 3 bản đĩa này (Q14).

## BUG-06. Thanh toán sai khách trong bản chụp

- **Mong đợi** (AC-8, INV-03): khách của thanh toán là khách của lượt thuê.
- **Thực tế**: 5 thanh toán của lượt thuê 4591 ghi cho 5 khách khác khách thuê (mã khách đã có trong `repro-output.txt`; không có dữ liệu cá nhân).
- **Tái hiện**: `repro.sql` dùng `is distinct from` (2/2 lần).

## BUG-07. Thanh toán sớm hơn ngày thuê trong bản chụp

- **Mong đợi** (AC-8, INV-04): thanh toán không sớm hơn ngày thuê.
- **Thực tế**: 14 665 thanh toán sớm hơn, từ 6 phút tới 211 ngày.
- **Tái hiện**: `repro.sql` (2/2 lần).

## Quan sát không thành bug

- O-05 (`active` lệch `activebool`), O-06 (nhân viên khác cửa hàng), O-07 (khách không hoạt động có lượt thuê), O-08 (lượt thuê không có hay có nhiều thanh toán), O-11 (`last_update` sớm hơn `rental_date`), O-13 (lượt mở quá hạn): không có quy tắc theo Q4 → Q7, Q20.

## Lịch sử thay đổi

| Ngày | Thay đổi | Lý do |
|---|---|---|
| 2026-12-23 | Tạo BUG-01 → BUG-07 | Bước 6 |
