# Spec review: pagila-rental-payment

Phân tích test của bước 1: đối tượng CSDL trong phạm vi, quan sát trên bản chụp, bảng phủ và câu hỏi.

- **Nguồn**: `requirement/requirement.md`; định nghĩa đối tượng đọc từ catalog bằng `python scripts/explore.py pagila <file.sql>` (file SQL ở `explore/`, kết quả ở `test-results/explore/`, không commit)
- **Bản chụp**: DS-01 Pagila, SHA-256 `071ee940…` (schema), `a88efa94…` (data); PostgreSQL 18.7
- **Kỹ thuật**: phân vùng tương đương, giá trị biên, bảng quyết định, chuyển trạng thái (CTFL v4.0.1 mục 4.2.1 → 4.2.4); đoán lỗi cho ràng buộc thiếu

## 1. Đối tượng trong phạm vi

| Đối tượng | Loại | Định nghĩa (tóm tắt) | Ghi chú |
|---|---|---|---|
| `public.rental` | bảng | `rental_id` khoá chính; `inventory_id`, `customer_id`, `staff_id` khoá ngoại; `return_date` cho phép rỗng; chỉ mục duy nhất (`rental_date`, `inventory_id`, `customer_id`) | Không có ràng buộc nào ngăn hai lượt thuê mở trên cùng bản đĩa |
| `public.inventory` | bảng | `inventory_id` khoá chính; khoá ngoại tới `film`, `store` | 4 581 bản đĩa, 2 cửa hàng |
| `public.payment` | bảng phân vùng | `RANGE (payment_date)`, 55 phân vùng tháng 2022-01 → 2026-07; khoá chính (`payment_date`, `payment_id`); `amount numeric(5,2)` không `CHECK` | Bảng cha không có khoá ngoại; chỉ 6 phân vùng đầu có khoá ngoại tới `rental`, `customer`, `staff`; không có phân vùng mặc định |
| `public.film_in_stock(int, int)` | function SQL | Trả tập `inventory_id` của phim ở cửa hàng mà `inventory_in_stock` đúng | Tham số ra tên `p_film_count` nhưng giá trị là mã bản đĩa (Q13) |
| `public.inventory_in_stock(int)` | function PL/pgSQL | Có sẵn khi không có lượt thuê nào, hay không có lượt nào `return_date` rỗng | Gọi gián tiếp qua `film_in_stock` |
| `public.inventory_held_by_customer(int)` | function PL/pgSQL | `SELECT customer_id INTO … WHERE return_date IS NULL` không `STRICT` | Nhiều lượt mở thì lấy một dòng bất kỳ (Q14) |
| `public.last_updated()` trigger `last_updated` | trigger `BEFORE UPDATE` | `NEW.last_update = CURRENT_TIMESTAMP` | Trên `rental`, `inventory` (và 13 bảng khác); không có trên `payment` |
| `db/migrations/001`, `002` | migration của đồ án | Thêm `rental.due_date` (mở rộng), bắt buộc cột (thu hẹp) | Viết ở bước 3 theo AC-11 |

## 2. Vai và quyền

- `qa_test`: `SELECT/INSERT/UPDATE/DELETE` trên bảng, `EXECUTE` trên function; không `TRUNCATE` (đọc bằng `has_table_privilege`, `explore/03-questions.sql`).
- Không function nào trong phạm vi là `SECURITY DEFINER` (`rewards_report` là, ngoài phạm vi).

## 3. Quan sát trên bản chụp

Mọi số đếm dưới đây là quan sát, không phải oracle (C-09; DB-03). Đơn vị đếm ghi ở từng dòng. Truy vấn ở `explore/02-data.sql`, `explore/03-questions.sql`.

| Mã | Quan sát | Số đếm (đơn vị) | Câu hỏi |
|---|---|---|---|
| O-01 | Lượt thuê của cùng bản đĩa chồng thời gian | 2 908 cặp lượt thuê | Q1 |
| O-02 | Bản đĩa có hai lượt thuê mở cùng lúc | 3 bản đĩa (1358, 1435, 2408) | Q1, Q14 |
| O-03 | Thanh toán sớm hơn ngày thuê của lượt thuê | 14 665 thanh toán; lệch 6 phút → 211 ngày | Q2 |
| O-04 | Khách của thanh toán khác khách của lượt thuê | 5 thanh toán, cùng lượt thuê 4591 | Q3 |
| O-05 | `customer.active` lệch `activebool` | 43 khách | Q4 |
| O-06 | Nhân viên khác cửa hàng của bản đĩa | 51 805 / 51 805 lượt thuê | Q5 |
| O-07 | Lượt thuê của khách không hoạt động | 222 lượt thuê | Q6 |
| O-08 | Lượt thuê chưa có thanh toán; lượt có nhiều thanh toán | 749 lượt; 1 lượt (6 thanh toán) | Q7 |
| O-09 | Phân vùng `payment` phủ 2022-01-01 → 2026-08-01 UTC; dữ liệu 2022-01-23 → 2026-07-28 | 55 phân vùng | Q11 |
| O-10 | Phân vùng có khoá ngoại | 6 / 55 phân vùng | Q12 |
| O-11 | `rental.last_update` sớm hơn `rental_date` | 15 862 lượt thuê | Q20 |
| O-12 | Thanh toán 0,00; giá trị nhỏ nhất, lớn nhất | 24 thanh toán; 0,00 → 11,99 | Q8 |
| O-13 | Lượt thuê mở | 241 lượt, đều quá 30 ngày | Q20 |

## 4. Bảng phủ: đối tượng × loại kiểm

| Đối tượng | Ràng buộc | Logic trong CSDL | Truy vấn đối soát | Giao dịch | Đồng thời | Migration | Quyền |
|---|---|---|---|---|---|---|---|
| `rental` | TC-005 (lượt mở thứ hai) | – | TC-006 (INV-01) | TC-020 | TC-007, TC-008, TC-009 | TC-022 → TC-025 | TC-021 |
| `inventory` | Ngoài phạm vi: khoá ngoại sẵn có, không thuộc rủi ro của luồng | – | – | – | – | – | – |
| `payment` | TC-013 (biên ngày), TC-014 (biên tiền), TC-015 (khoá ngoại) | TC-012 (định tuyến phân vùng) | TC-016 (INV-02), TC-017 (INV-03), TC-018 (INV-04), TC-019 (INV-05) | TC-020 | Ngoài phạm vi: không có ghi đồng thời trên cùng thanh toán trong luồng | – | TC-021 |
| `film_in_stock` | – | TC-001, TC-002 | – | – | – | – | – |
| `inventory_held_by_customer` | – | TC-003, TC-004 | – | – | – | – | – |
| trigger `last_updated` | – | TC-010 (`rental`), TC-011 (`inventory`) | – | – | – | TC-022 (luật `last_update`) | – |
| migration 001, 002 | TC-023 (`NOT NULL` sau thu hẹp) | TC-023 (trigger tương thích) | TC-024 (INV-06) | – | TC-025 (`lock_timeout`) | TC-022 | – |

- Ô "–" theo dòng: `film_in_stock`, `inventory_held_by_customer` là function chỉ đọc, không có ràng buộc, không ghi nên không có giao dịch, đồng thời riêng; quyền `EXECUTE` của vai test đã đọc ở mục 2, ngoài Q18; trigger `last_updated` không có ràng buộc, quyền riêng, đồng thời của nó là đồng thời của `UPDATE` (TC-009); `rental`, `payment` không có logic trong CSDL ngoài trigger và function đã có dòng riêng; migration không có quyền riêng (chạy bằng vai chủ, DB-02).
- Ràng buộc sẵn có của `rental` (khoá chính, 3 khoá ngoại, chỉ mục duy nhất `rental_date`, `inventory_id`, `customer_id`) không có TC riêng: không thuộc rủi ro của AC; bộ mẫu `example` của code mẫu đã kiểm khoá ngoại `inventory` và chỉ mục duy nhất (TC-001, TC-002 của `example`); TC-007 dùng hai khách khác nhau để lỗi mong đợi không đến từ chỉ mục này.
- Cột chữ tiếng Việt (DB-10): không có; dữ liệu Pagila tiếng Anh, luồng không nhận chữ do người dùng nhập (CK-DB-11 không áp).

## 5. Rủi ro sản phẩm và độ sâu

| Rủi ro | Khả năng × ảnh hưởng | Độ sâu |
|---|---|---|
| Một bản đĩa ở tay hai khách (tồn kho sai) | Cao × cao (không có ràng buộc, đã có trong dữ liệu) | Ràng buộc, đồng thời ×20, đối soát |
| Thanh toán mồ côi, âm, sai khách, sai ngày (tiền sai) | Cao × cao (6/55 phân vùng có khoá ngoại, không `CHECK`) | Biên, phân vùng tương đương, đối soát kèm đối chứng âm |
| Không ghi được thanh toán ở ngày hiện tại | Cao × cao (phân vùng hết 2026-07) | Biên ngày theo phân vùng |
| Hàm tồn kho trả sai | Trung bình × cao | Oracle độc lập trên nhiều phim, chuyển trạng thái |
| `last_update` không phản ánh lần sửa cuối | Thấp × trung bình | Bảng quyết định 7 luật |
| Migration làm mất, sai dữ liệu hay khoá bảng lâu | Trung bình × cao | Lên / xuống / lên, băm, `lock_timeout` |

## 6. Câu hỏi

Q1 → Q23 ở `q-and-a.md`; câu trả lời của vai PM là nguồn của bất biến INV-01 → INV-06 (`casebook.md`).

## Lịch sử thay đổi

| Ngày | Thay đổi | Lý do |
|---|---|---|
| 2026-12-23 | Tạo spec review | Bước 1 |
| 2026-12-23 | Lý do của ô "–" trong bảng phủ | Review test-design D-10 |
