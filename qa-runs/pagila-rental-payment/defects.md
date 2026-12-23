# Bug report: pagila-rental-payment

Bug của luồng thuê và thanh toán, tìm ở lần chạy chính thức `run-20261223T114604Z` và duyệt ở HITL #3 (`triage.md` mục 3).

- **Ticket**: requirement mô phỏng `requirement/requirement.md` (AC-1 → AC-11)
- **Ngày, người báo**: 2026-12-23, bug-reporter (orchestrator)
- **Engine**: PostgreSQL 18.7 (Debian 18.7-1.pgdg13+5), ảnh `pgvector/pgvector@sha256:63e9cea029fb69c2afb405eadc3e39e40d0619028d7745d203c04fd3352d3f2d`
- **Bản chụp**: DS-01 Pagila commit `6ea53f812254c91a602f61c0ef62beca3fa676b1`; SHA-256 `071ee940a73c8f4fad2997185788065291607e2c55559e3747959e8275391536` (schema), `a88efa94c7ae8bc9cf55def4efc9f164d064d5b9cd93f11719ba3b5ace1602f7` (data)
- **Mức cô lập**: READ COMMITTED (mặc định) trừ khi ghi khác
- **Lưu ý**: Pagila không có đặc tả nghiệp vụ. Mỗi bug là lệch so với ticket mô phỏng của đồ án, không phải lỗi được tác giả Pagila công nhận; đồ án không báo ngược về dự án gốc.

## Đọc nhanh

- 4 bug sản phẩm (ràng buộc, vận hành phân vùng), đều High, P1: BUG-01 tồn kho, BUG-02 và BUG-04 tiền, BUG-03 chặn thu tiền ở ngày hiện tại.
- 3 bug chất lượng dữ liệu của bản chụp: BUG-05 (Medium), BUG-06 (Critical), BUG-07 (Medium).
- Mọi bug `Deferred`: dữ liệu mẫu không có đội sửa (pipeline mục 9); test của bug giữ đỏ, CI so lần nháp với lần chính thức nên không nới test.
- RTM (`rtm.md`, sinh bằng script) không có cột bug; bảng dưới là liên kết bug → AC → TC.

## Cách tái hiện chung

- **Điều kiện trước**: container `qa-db` chạy đúng digest; template `pagila` nạp bằng `python db/load_snapshot.py` khớp bản ghim.
- **Bước**:
  1. Sao template thành CSDL mới: `create database <tên> template pagila` bằng vai `qa_test` (kết nối autocommit).
  2. Chạy file bằng psql với vai `qa_test`: từ máy `psql -X -h 127.0.0.1 -p 55432 -U qa_test -d <tên> -f <repro.sql>`; lần tái hiện của đồ án chạy psql trong container `qa-db` qua TCP (`-h 127.0.0.1 -p 5432`), cùng vai.
  3. Xoá CSDL: `drop database <tên> with (force)`.
- Mỗi `repro.sql` viết tay, khác code test (cách chọn dữ liệu, giá trị, cách đếm), in phiên bản máy chủ, tên CSDL, vai, trạng thái trước / sau và mã SQLSTATE (`VERBOSITY verbose`); thay đổi rollback ở cuối. Đã chạy 2 lần mỗi bug, mỗi lần trên CSDL mới; kết quả ở `repro-output.txt` cùng thư mục.

## Bug

| Mã | Tiêu đề | Loại | Severity | Priority | Trạng thái | AC | TC |
|---|---|---|---|---|---|---|---|
| BUG-01 | [Thuê] CSDL nhận lượt thuê mở thứ hai trên cùng bản đĩa | Sản phẩm (ràng buộc thiếu) | High | P1 | Deferred | AC-3 (b) | TC-005, TC-007 |
| BUG-02 | [Thanh toán] 49/55 phân vùng thiếu khoá ngoại: thanh toán mồ côi được ghi | Sản phẩm (ràng buộc thiếu) | High | P1 | Deferred | AC-7 | TC-015 |
| BUG-03 | [Thanh toán] Không có phân vùng từ 2026-08-01 UTC: thanh toán ở ngày hiện tại bị từ chối | Sản phẩm (vận hành phân vùng) | High | P1 | Deferred | AC-5 | TC-013 |
| BUG-04 | [Thanh toán] `amount` nhận số âm | Sản phẩm (ràng buộc thiếu) | High | P1 | Deferred | AC-6 | TC-014 |
| BUG-05 | [Thuê, dữ liệu] 2 908 cặp lượt thuê chồng thời gian trên cùng bản đĩa | Chất lượng dữ liệu | Medium | P2 | Deferred | AC-3 (a) | TC-006 |
| BUG-06 | [Thanh toán, dữ liệu] 5 thanh toán ghi cho khách khác khách của lượt thuê | Chất lượng dữ liệu | Critical | P3 | Deferred | AC-8 | TC-017 |
| BUG-07 | [Thanh toán, dữ liệu] 14 665 thanh toán sớm hơn ngày thuê | Chất lượng dữ liệu | Medium | P3 | Deferred | AC-8 | TC-018 |

Lý do severity (kế hoạch mục 5.1) và priority (P1 sửa trước khi dùng cho tiền thật, P2 đợt tới, P3 khi có thời gian):

| Mã | Severity vì | Priority vì |
|---|---|---|
| BUG-01 | Tồn kho sai: một bản đĩa ở tay hai khách, xảy ra cả khi hai phiên đồng thời | P1: mọi lượt thuê đều đi qua; ứng dụng không tự chặn được ở READ COMMITTED |
| BUG-02 | Ghi được thanh toán không thuộc lượt thuê, khách, nhân viên nào: dữ liệu sai về tiền | P1: mọi thanh toán từ 2022-07 không được bảo vệ |
| BUG-03 | Chặn thu tiền ở ngày hiện tại | P1: luồng thanh toán ngừng hẳn, không có cách tránh |
| BUG-04 | Ghi được số tiền sai | P1: là điều kiện trước khi dùng cho tiền thật (như BUG-01, lý do "ứng dụng tự kiểm được" không hạ priority vì CSDL là chốt chặn cuối) |
| BUG-05 | Dữ liệu tồn kho lịch sử sai, không phải tiền | P2: phải xử lý trước bản sửa của BUG-01 (3 bản đĩa hai lượt mở chặn việc tạo chỉ mục duy nhất) |
| BUG-06 | Critical: tiền đã ghi cho sai khách (kế hoạch 5.1: sai tiền đã ghi) | P3: 5 dòng của một lượt thuê, dữ liệu lịch sử của bản chụp, không có đội sửa |
| BUG-07 | Thời điểm thanh toán sai, số tiền không sai | P3: không ảnh hưởng số dư theo số tiền |

## BUG-01. [Thuê] CSDL nhận lượt thuê mở thứ hai trên cùng bản đĩa

- **Mong đợi** (AC-3 (b), Q1): lượt thuê mở thứ hai trên bản đĩa đang có lượt mở bị từ chối (`23505` hay `23P01`), kể cả khi hai phiên ghi đồng thời.
- **Thực tế**: ghi được. `rental` không có ràng buộc nào trên `inventory_id` cho lượt mở; chỉ mục duy nhất sẵn có là (`rental_date`, `inventory_id`, `customer_id`), khác khách hay khác giờ là qua.
- **Bước** (`repro.sql`): 1. chọn bản đĩa sẵn có mã lớn nhất; 2. đọc số lượt mở; 3. thêm lượt mở cho khách 10; 4. thêm lượt mở cho khách 20; 5. đọc lại.
- **Trước / sau**: lượt mở của bản đĩa 0 → 2 (2/2 lần).
- **Đồng thời** (TC-007, READ COMMITTED, N = 20, lần chính thức): hai phiên cùng thấy `inventory_in_stock` đúng, cùng commit: 0/20 lần đúng một lượt mở. Ở SERIALIZABLE (TC-008) phiên sau nhận `40001` 20/20, là một trong các mã Q17 chấp nhận; nên ứng dụng chạy ở SERIALIZABLE tránh được, ở READ COMMITTED thì không có gì chặn.
- **Bằng chứng**: `run-results/run-20261223T114604Z.log` (TC-005, TC-007), [evidence/bugs/BUG-01/](evidence/bugs/BUG-01/repro.sql).
- **Gợi ý sửa** (không làm, ngoài phạm vi): chỉ mục duy nhất một phần `unique (inventory_id) where return_date is null`, sau khi xử lý BUG-05.

## BUG-02. [Thanh toán] 49/55 phân vùng thiếu khoá ngoại

- **Mong đợi** (AC-7, Q12): thanh toán tham chiếu lượt thuê, khách, nhân viên không tồn tại bị từ chối `23503` ở mọi phân vùng.
- **Thực tế**: 55 phân vùng, 6 có khoá ngoại (2022-01 → 2022-06), bảng cha không có khoá ngoại nào. Ở 49 phân vùng còn lại, thanh toán mồ côi được ghi.
- **Bước** (`repro.sql`): 1. đếm phân vùng có khoá ngoại; 2. thanh toán với lượt thuê không có, ngày 2022-04-10; 3. cùng giá trị, ngày 2025-11-10; 4. thanh toán với khách không có, ngày 2025-11-10.
- **Trước / sau**: bước 2 bị từ chối `23503`; bước 3, 4 ghi vào `payment_p2025_11` (2/2 lần). Nhánh nhân viên không có: TC-015 ở lần chính thức.
- **Bằng chứng**: log TC-015, [evidence/bugs/BUG-02/](evidence/bugs/BUG-02/repro.sql).
- **Gợi ý sửa**: khoá ngoại trên bảng cha để mọi phân vùng kế thừa.

## BUG-03. [Thanh toán] Không có phân vùng từ 2026-08-01 UTC

- **Mong đợi** (AC-5, Q11, Q23): thanh toán ghi được tới ngày hiện tại; phân vùng của tháng có trước khi tháng bắt đầu.
- **Thực tế**: không có phân vùng mặc định; phân vùng muộn nhất `payment_p2026_07` `[2026-07-01, 2026-08-01)`. Thanh toán `2026-08-01 00:00 UTC` và `now()` (2026-12-23) bị từ chối `23514` "no partition of relation "payment" found for row".
- **Bước** (`repro.sql`): 1. kiểm phân vùng mặc định; 2. đọc phân vùng muộn nhất; 3. thanh toán `2026-08-01 00:00 UTC`; 4. thanh toán `now()`.
- **Trước / sau**: bước 3, 4 lỗi `23514`, không ghi gì (2/2 lần). Kết quả của bước 4 phụ thuộc ngày chạy; bước 3 thì luôn đỏ.
- **Bằng chứng**: log TC-013, [evidence/bugs/BUG-03/](evidence/bugs/BUG-03/repro.sql).
- **Gợi ý sửa**: tạo phân vùng tháng trước kỳ (việc định kỳ) hay phân vùng mặc định kèm giám sát.

## BUG-04. [Thanh toán] `amount` nhận số âm

- **Mong đợi** (AC-6, Q8): số âm bị từ chối.
- **Thực tế**: `amount numeric(5,2)` không có `CHECK`; -0,01 (TC-014) và -5,00 (`repro.sql`) được ghi. Biên trên đúng: 1000,00 và 999,995 bị từ chối `22003`; làm tròn đúng (1,005 → 1,01; -0,004 → 0,00).
- **Bước** (`repro.sql`): 1. đếm thanh toán âm; 2. thêm thanh toán -5,00; 3. đếm lại.
- **Trước / sau**: 0 → 1 thanh toán âm (2/2 lần).
- **Bằng chứng**: log TC-014, [evidence/bugs/BUG-04/](evidence/bugs/BUG-04/repro.sql).
- **Gợi ý sửa**: `check (amount >= 0)` trên bảng cha.

## BUG-05. [Thuê, dữ liệu] Lượt thuê chồng thời gian trong bản chụp

- **Mong đợi** (AC-3 (a), INV-01): khoảng `[rental_date, return_date)` của cùng bản đĩa không chồng.
- **Thực tế**: 2 908 cặp chồng; 3 bản đĩa (1358, 1435, 2408) có hai lượt mở, lượt cũ từ 2022-02-14.
- **Bước** (`repro.sql`, chỉ đọc): đếm bằng `tstzrange … &&` (khác truy vấn của `casebook.md`), liệt kê 3 cặp đầu và các bản đĩa hai lượt mở.
- **Kết quả**: 2 908 cặp, 3 bản đĩa (2/2 lần).
- **Hệ quả**: `inventory_held_by_customer` trả một khách bất kỳ cho 3 bản đĩa này (Q14).

## BUG-06. [Thanh toán, dữ liệu] Thanh toán sai khách trong bản chụp

- **Mong đợi** (AC-8, INV-03): khách của thanh toán là khách của lượt thuê.
- **Thực tế**: 5 thanh toán của lượt thuê 4591 ghi cho 5 khách khác khách thuê (chỉ mã, không có dữ liệu cá nhân).
- **Bước** (`repro.sql`, chỉ đọc): đếm và liệt kê bằng `is distinct from` (2/2 lần).

## BUG-07. [Thanh toán, dữ liệu] Thanh toán sớm hơn ngày thuê trong bản chụp

- **Mong đợi** (AC-8, INV-04): thanh toán không sớm hơn ngày thuê.
- **Thực tế**: 14 665 thanh toán sớm hơn, từ 6 phút tới 211 ngày.
- **Bước** (`repro.sql`, chỉ đọc): đếm, khoảng lệch nhỏ nhất và lớn nhất, 3 dòng đầu (2/2 lần).

## Quan sát không thành bug

- O-05 (`active` lệch `activebool`), O-06 (nhân viên khác cửa hàng), O-07 (khách không hoạt động có lượt thuê), O-08 (lượt thuê không có hay có nhiều thanh toán), O-11 (`last_update` sớm hơn `rental_date`), O-13 (lượt mở quá hạn): không có quy tắc theo Q4 → Q7, Q20.

## Lịch sử thay đổi

| Ngày | Thay đổi | Lý do |
|---|---|---|
| 2026-12-23 | Tạo BUG-01 → BUG-07 | Bước 6 |
| 2026-12-23 | BUG-04 P1, BUG-06 Critical; cách chạy psql khớp lần tái hiện; link bằng chứng | Review PM đóng đợt PM-C-02, review cuối F-07 |
| 2026-12-23 | Khối "Đọc nhanh", cách tái hiện chung, bước đánh số, lý do severity và priority (BUG-04 P2, BUG-05 P2, BUG-06 High); `repro.sql` thêm đầu (phiên bản, CSDL, vai, SQLSTATE), trạng thái trước, nhánh khách mồ côi, phân vùng mặc định; chạy lại 2 lần | Review defects B-01 → B-10 |
