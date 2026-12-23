# Review: test-impl, pagila-rental-payment

Biên bản review bước `[2]` hiện thực test của feature pagila-rental-payment: test case, kế hoạch dữ liệu, truy vấn vi phạm, đối chứng âm và truy vấn kỳ vọng độc lập.

- **Ngày · Reviewer**: 2026-12-23 · qa-reviewer
- **Phiên bản soát**: trước commit đầu
- **Kết luận**: Đạt có điều kiện. Cấu trúc TC, ba lớp dữ liệu và thông số test đồng thời đủ; nhưng đối chứng âm của ba bất biến không chạy được, ba TC không thể đỏ, và nhãn cổng ghi trước review. Sửa các điểm Lớn rồi soát lượt 2 trước khi chốt HITL #2.
- **Số phát hiện**: Nghiêm trọng 0, Lớn 6, Nhỏ 12, Nghi ngờ 0
- **Phạm vi · Nguồn đối chiếu**: `test-cases.csv`, `data-plan.md`, `casebook.md` (truy vấn, đối chứng âm, truy vấn kỳ vọng), `viewpoint.csv`, `requirement/requirement.md`, `q-and-a.md`; `scripts/lib/sqlguard.py` (`negative_control`), `tests/conftest.py` (fixture `neg`); `checklist-database-sql.md` (CK-DB-01, 05, 06, 07, 16), `rules-database-sql.md` (DB-03, 04, 05, 06, 17, 18, 19)

## Phạm vi và cách kiểm

- `check_docs.py pagila-rental-payment`: 0 lỗi, 0 cảnh báo (máy không bắt các điểm dưới đây).
- Đếm lại: 25 TC; `data_layer` ghi đủ cả 25 và khớp bảng ba lớp ở `data-plan.md` mục 1 (snapshot 2, transaction 15, disposable 8 TC); 6 INV, mỗi INV có đúng một TC mang cột `invariant` (TC-006, 016, 017, 018, 019, 024); 3 TC đồng thời (TC-007 → 009) đều có mức cô lập, thứ tự, timeout, N = 20.
- Đọc mã của fixture `neg` và `negative_control` để biết đối chứng âm thật sự chạy thế nào (xem M-01).
- Chạy truy vấn vi phạm INV-01, 03, 04, 02, 05 trên bản chụp (chỉ đọc): 2 908, 5, 14 665, 0, 0 dòng. Truy vấn INV-01 trả đúng 2 908 cặp như O-01.
- Kiểm cấu trúc `rental`: cột `uuid` `NOT NULL` mặc định `uuidv7()`; chỉ mục duy nhất (`rental_date`, `inventory_id`, `customer_id`); không có ràng buộc nào ngăn lượt mở thứ hai.

## Checklist

| Mã | Kết quả | Bằng chứng |
|---|---|---|
| CK-DB-01 | Đạt có điều kiện | Truy vấn kỳ vọng của hai function chỉ đọc bảng gốc, không gọi function nào của Pagila (DB-19); oracle TC-004, TC-010, TC-023 tính tay. Điều kiện: M-03 |
| CK-DB-05 | Không đạt | M-01; M-02 (nhánh `or` của INV-02), M-14 |
| CK-DB-06 | Đạt có điều kiện | TC-013, 014, 015, 020, 021 đọc lại số dòng sau mỗi lần bị từ chối. TC-005 đọc lại số lượt mở (có). Thiếu ở M-11 |
| CK-DB-07 | Đạt có điều kiện | Mức cô lập, thứ tự, `lock_timeout`, N = 20 có. Thiếu: giới hạn chờ luồng (M-12); mã lỗi TC-008 (M-04) |
| CK-DB-16 | Đạt có điều kiện | Ba lớp, người duyệt test phá huỷ ghi. Điều kiện: M-00, M-13 |
| CK-DB-02 | Đạt có điều kiện | BVA chỉ cho ngày, tiền. Bảng quyết định chưa đủ kết hợp (M-09, M-10) |

## A. Phát hiện mới

| # | Vấn đề | Bằng chứng | Mức | Đề xuất |
|---|---|---|---|---|
| M-00 | Nhãn cổng và trạng thái TC ghi trước review | `data-plan.md`: `Chốt HITL #2`; `casebook.md`: "Chốt HITL #2 (truy vấn)"; `test-cases.csv`: cột `status` của 25 TC đều `approved`. Pipeline mục 5.1: HITL #2 sau `[2]` và review; `run_tests.py --official` chỉ đọc nhãn (DB-20) | Lớn | Gỡ nhãn, đặt `status = draft` cho tới khi review đạt và QA lead duyệt. Cùng lỗi như D-01 |
| M-01 | Đối chứng âm của INV-01, INV-03, INV-04 không chạy được | `negative_control` (`scripts/lib/sqlguard.py`, bước 1): nếu truy vấn trả dòng trên dữ liệu thì ném `InvariantViolated` trước khi chạy câu phá. Bản chụp trả 2 908, 5, 14 665 dòng (đếm). `casebook.md` thừa nhận "fixture dừng ở bước 1", nên câu phá "ghi sẵn" không bao giờ chạy; `neg` ghi cố định `before: 0`. Ba truy vấn đó chưa chứng minh bắt được dòng sai (DB-03, C-02, C-11; CK-DB-05); TC-006, 017, 018 sẽ chỉ ra "Chưa đủ bằng chứng" | Lớn | Tách mỗi TC làm hai: (a) kiểm trên bản chụp, kết quả dự kiến `data-issue`; (b) đối chứng âm trên CSDL dùng một lần đã xoá các dòng vi phạm (hoặc chỉ giữ một bản đĩa, một khách sạch), lớp `disposable`, ghi vào `data-plan.md` mục 1 và 4. Hoặc mở rộng `neg` so số dòng trước và sau câu phá (n, n + k, n); việc đó đổi kit nên cần quyết định riêng |
| M-02 | Truy vấn INV-02 có ba nhánh `or`, đối chứng âm chỉ thử nhánh `rental_id` | `casebook.md` INV-02 bước 2 và `test-cases.csv` TC-016: chỉ `rental_id` ngoài miền. Nhánh `customer`, `staff` có thể sai (vd gõ nhầm tên cột) mà truy vấn vẫn trả 0 | Nhỏ | Ba lần phá, mỗi nhánh một lần, trong cùng TC |
| M-03 | TC-009 và TC-020 không có đối tượng đang test, nên không thể đỏ | TC-009: câu `UPDATE … WHERE return_date IS NULL` do chính test viết, kết quả "A 1 dòng, B 0 dòng" là hành vi `READ COMMITTED` của PostgreSQL. TC-020: lỗi 22003 và hoàn tác savepoint cũng là hành vi engine. Pagila không có function thuê hay trả (`spec-review.md` mục 1). Hai TC xanh trên mọi bản Pagila (C-02; xem D-04) | Lớn | Sau khi chốt D-04: hoặc gắn TC với đối tượng thật (function, trigger của migration), hoặc đổi `type` thành hồi quy engine, ghi chú không tính độ phủ AC-3 vế trả và AC-9, và không đếm vào bảng phủ spec-review |
| M-04 | TC-008 đòi đúng mã 40001, mâu thuẫn với Q17 | `test-cases.csv` TC-008: "B lỗi 40001"; `q-and-a.md` Q17 chấp nhận `23505`, `23P01`, `40001`. Nếu CSDL sửa bằng ràng buộc duy nhất, mã có thể khác; kỳ vọng suy từ hành vi hiện tại của engine (C-09) | Lớn | Kỳ vọng: A commit, B nhận một trong ba mã của Q17, đúng một lượt mở. Sửa cả `data-plan.md` mục 2 |
| M-05 | TC-001 thiếu phân vùng "bản đĩa chưa từng được thuê" | AC-1 và VP-01 nêu ca này; TC-001 bước 1 liệt kê bốn cặp, không có ca này. Bản chụp có 0 bản đĩa chưa từng thuê (đếm), nên chỉ tạo được bằng dữ liệu test; TC-001 là lớp `snapshot` (chỉ đọc) nên không tạo được | Lớn | Thêm TC (lớp `transaction`): chèn bản đĩa mới, gọi `film_in_stock`, mong có trong tập; oracle tính tay. Hoặc đổi TC-004 bước 1 cho cả hai hàm |
| M-06 | TC-022 chỉ chạy một chu trình hai pha; AC-11 đòi từng pha | `test-cases.csv` TC-022: up (001, 002), down tới V0, up lại. Chưa thử 001 lên/xuống/lên riêng, 002 xuống về trạng thái sau 001 (cột cho phép rỗng, trigger tương thích trở lại) | Lớn | Thêm bước: 001 up, down, up; 002 up, down (kiểm `due_date` cho phép rỗng, ghi của code cũ chạy lại), up. Kiểm thêm kiểu, mặc định, chỉ mục của cột (DB-07) |
| M-07 | TC-013 hai biên đầu của phân vùng cuối lấy từ dữ liệu, ca `now()` phụ thuộc đồng hồ | TC-013 bước 3, 4, 5. Phân vùng dừng ở 2026-08-01 nên bước 4, 5 dự kiến đỏ trong lần chạy này (ghi chú không nói) | Nhỏ | Ghi "bước 4, 5 dự kiến `real-bug` nếu không có phân vùng" ở cột `notes`; sau khi trả lời câu hỏi ngày tương lai (D-03) thêm ca ngày hiện tại cộng một ngày; đọc `now()` một lần ở đầu test |
| M-08 | TC-014 thiếu biên làm tròn × giới hạn | Bước 1 → 5: -0,01; 0,00; 999,99; 1000,00; 1,005. Chưa có 999,995 (làm tròn lên 1000,00 nên vượt kiểu), -0,004 (làm tròn về 0) | Nhỏ | Thêm 999,995 (mong lỗi 22003) và -0,004 (mong ghi được, lưu 0,00) |
| M-09 | TC-023 bảng quyết định thiếu một kết hợp | Điều kiện: pha (001, 002) × code ghi có `due_date` hay không. Có 3 trong 4; thiếu pha 001 + ghi có `due_date` (giữ nguyên hay trigger ghi đè?) | Nhỏ | Thêm ca thứ tư và câu hỏi ngắn ở Q&A nếu requirement chưa nói |
| M-10 | TC-010 bảng quyết định thiếu kết hợp | Có 5 luật R1 → R5. Thiếu: `UPDATE` tự ghi `last_update` kèm đổi cột khác; `INSERT` truyền `last_update` NULL | Nhỏ | Thêm hai luật hoặc ghi lý do rút gọn (CTFL 4.2.3) |
| M-11 | TC-005 không thử cùng khách, và TC-007 chấp nhận `23505` có thể đến từ chỉ mục sẵn có | `rental` có chỉ mục duy nhất (`rental_date`, `inventory_id`, `customer_id`); hai lượt cùng giờ giao dịch, cùng bản đĩa, cùng khách sẽ báo `23505` mà không phải do ràng buộc của AC-3. TC-005 nêu khách A, B khác nhau (đúng); TC-007 chưa nêu | Nhỏ | Ghi rõ A, B khác khách ở TC-007, TC-008; kiểm tên ràng buộc trong lỗi khi thấy `23505` |
| M-12 | Test đồng thời thiếu giới hạn chờ luồng | `data-plan.md` mục 2 chỉ có `lock_timeout` 5 s; TC-009 "B chờ khoá, luồng riêng" không nói thời hạn `join` luồng | Nhỏ | Thêm `statement_timeout` mỗi phiên và thời hạn `join` luồng; hết hạn thì tính lần lặp đó là lỗi, không treo cả lần chạy (DB-06) |
| M-13 | Người duyệt test phá huỷ là orchestrator, tác giả của TC | `data-plan.md` mục 4 | Nhỏ | Như I-05 ở `review-intake.md`: giữ ủy quyền nhưng chủ đồ án xác nhận sau; ghi ràng buộc "chỉ CSDL dùng một lần" (đã có) |
| M-14 | Khi đối tượng được sửa, đối chứng âm của INV-02, INV-05 không thực hiện được bằng vai test | `casebook.md` INV-02 và INV-05 ghi "tắt ràng buộc trên bản sao dùng một lần"; `qa_test` không phải chủ bảng và không `ALTER` (TC-021, DB-02); TC-016, TC-019 ở lớp `transaction` | Nhỏ | Ghi cách làm khi có khoá ngoại và `CHECK`: lớp `disposable`, vai chủ qua fixture `migrate` gỡ ràng buộc rồi chạy câu phá; hoặc đổi câu phá dùng cách khác với dữ liệu hợp lệ |
| M-15 | TC-025 chờ "khoảng 5 s" không có dung sai; không nói pha nào | `test-cases.csv` TC-025 bước 2 "up" | Nhỏ | Ghi: lỗi trong khoảng từ 5 s tới 5 s cộng dung sai cố định (vd 10 s); chạy cho mỗi pha; kiểm mã lỗi `55P03` |
| M-16 | TC-021 chỉ thử `ALTER` trên `payment`, AC-10 nói cả bảng thuê | `test-cases.csv` TC-021 bước 3 | Nhỏ | Thêm `ALTER TABLE rental` |
| M-17 | TC-015 bước 3 gộp hai giá trị sai | "customer_id, staff_id không tồn tại" trong một lần chèn: lỗi của giá trị này che giá trị kia (EP, mục 3.4 của agent) | Nhỏ | Tách thành hai lần chèn |

Đếm: Lớn gồm M-00, M-01, M-03, M-04, M-05, M-06 (6 mục); Nhỏ gồm M-02, M-07 → M-17 (12 mục).

## B. Thiếu sót

- Không có TC cho vế "đã trả chồng nhau" của AC-3 (chờ Q22, xem D-02).
- Không có TC `EXECUTE` cho hai function (xem D-10).
- Chưa có cách xử lý lần chạy chính thức với ba TC dự kiến `data-issue` (TC-006, 017, 018): `data-plan.md` hay `triage.md` nên ghi nhãn mong đợi để lần chạy đầu không bị đọc là lỗi script.

## C. Không nhất quán giữa các file

- `casebook.md` đầu file nói "Bất biến mà bản chụp đã vi phạm … cho thấy truy vấn đỏ được ngay trên dữ liệu", nhưng quy tắc DB-03 và fixture `neg` yêu cầu 0 dòng ở bước 1 (M-01).
- TC-008 và `data-plan.md` mục 2 đòi 40001, Q17 chấp nhận ba mã (M-04).

## D. Sai kỹ thuật / sai chuẩn

- Truy vấn INV-01 đúng: khoảng nửa mở, `coalesce(…, 'infinity')`, mỗi cặp một lần; kiểm trực tiếp trả 2 908 cặp. INV-02 đúng (`not exists`, các cột `NOT NULL`). INV-03, 04 nối nhiều-một đúng. INV-05 đúng. INV-06 đúng về logic (xem D-08 về múi giờ).
- Truy vấn kỳ vọng hai function đi đường khác (bảng gốc, đếm); `%s` tham số hoá (DB-08, DB-19). `film_in_stock` với tham số NULL trả tập rỗng đúng với Q13.
- Oracle độc lập của TC-004, TC-010, TC-023 tính tay hoặc `transaction_timestamp()`; Đạt.
- `data_layer` mỗi TC khớp ba lớp; test cần commit đều ở lớp `disposable`.

## E. Đề xuất quy trình

- Kit: `neg` nên hỗ trợ bất biến mà bản chụp đã vi phạm (so số dòng trước và sau), vì Pagila có nhiều dữ liệu vi phạm; ghi vào bài học topic.

## Việc cần làm trước khi sang bước sau

1. M-00, M-01, M-03, M-04, M-05, M-06 (Lớn): sửa rồi soát lượt 2.
2. M-02, M-07 → M-17 (Nhỏ): sửa cùng lượt.
3. Sau khi sửa: chạy lại `check_docs.py`; chốt HITL #2 khi lượt 2 đạt.

Kết luận: Đạt có điều kiện.

## Xử lý sau review

| # | Bên sửa xử lý | Ghi chú |
|---|---|---|
| M-00 → M-17 | Xem mục \"Xử lý phát hiện\" cuối file | |

## Xử lý phát hiện (lượt sửa của orchestrator, 2026-12-23)

| Mã | Xử lý |
|---|---|
| M-00 | Như D-01: nhãn `Chốt HITL #2` ghi sau lượt sửa |
| M-01 | TC-006, TC-017, TC-018: đối chứng âm chạy trên dữ liệu sửa tạm trong savepoint, rồi kiểm dữ liệu gốc; lần nháp 3 có bản ghi đỏ của `neg` cho cả ba |
| M-02 | TC-016 gọi `neg` ba lần, mỗi nhánh một lần |
| M-03 | Như D-04 |
| M-04 | Như D-05; `data-plan.md` mục 2 sửa theo |
| M-05 | TC-002 bắt đầu bằng bản đĩa mới chưa từng thuê |
| M-06 | Như D-06; TC-022 kiểm thêm kiểu, mặc định, trigger của cột |
| M-07 | TC-013 ghi chú biên cấu trúc và phụ thuộc đồng hồ |
| M-08 | TC-014 thêm 999,995 và -0,004 |
| M-09 | TC-023 thêm ca pha 001 + có `due_date` |
| M-10 | TC-010 thêm R6 (không khớp dòng nào), R7 (nhiều dòng một lệnh) |
| M-11 | TC-007, `data-plan.md` ghi hai phiên khác khách |
| M-12 | `statement_timeout` 15 s mỗi phiên; `join` 10 s |
| M-13 | Như I-05 |
| M-14 | INV-02, INV-05 ghi cách đổi câu phá khi đối tượng được sửa |
| M-15 | TC-025 ghi dung sai 4–30 s và pha 001 |
| M-16 | TC-021 thêm `ALTER TABLE rental` |
| M-17 | TC-015 tách khách và nhân viên thành hai bước (test đã tách sẵn) |
