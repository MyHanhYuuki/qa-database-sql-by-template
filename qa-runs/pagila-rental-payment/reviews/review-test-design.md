# Review: test-design, pagila-rental-payment

Biên bản review bước `[1]` thiết kế test của feature pagila-rental-payment: requirement mô phỏng, spec review, viewpoint, Q&A, bất biến trong sổ truy vấn.

- **Ngày · Reviewer**: 2026-12-23 · qa-reviewer
- **Phiên bản soát**: trước commit đầu
- **Kết luận**: Đạt có điều kiện. Khung thiết kế đủ và số liệu quan sát khớp; còn bốn điểm Lớn (cổng ghi trước review, AC-3 mơ hồ, biên ngày lấy từ dữ liệu, hai AC không có đối tượng test) phải sửa trước khi chốt HITL #1.
- **Số phát hiện**: Nghiêm trọng 0, Lớn 4, Nhỏ 6, Nghi ngờ 1
- **Phạm vi · Nguồn đối chiếu**: `requirement/requirement.md`, `spec-review.md`, `viewpoint.csv`, `q-and-a.md`, `casebook.md` (phần INV-01 → INV-06 và truy vấn kỳ vọng), `explore/*.sql`, `intake.md`; `checklist-database-sql.md` (CK-DB-01, 02, 10, 11, 21), `rules-database-sql.md`

## Phạm vi và cách kiểm

- `check_docs.py pagila-rental-payment`: 0 lỗi, 0 cảnh báo.
- Tự đếm lại trên bản chụp bằng truy vấn chỉ đọc (vai test, giao dịch rollback). Kết quả khớp tài liệu: O-01 2 908 cặp (truy vấn INV-01 trả đúng 2 908); O-02 3 bản đĩa; O-03 14 665; O-04 5; O-06 51 805 lượt thuê; O-09 55 phân vùng; O-10 6 phân vùng có khoá ngoại; O-12 24 thanh toán 0,00 và 0 thanh toán âm; O-13 241 lượt mở.
- Đếm thêm để kiểm thiết kế: 0 bản đĩa chưa từng được thuê; 0 cặp lượt thuê "chạm nhau" (trả đúng lúc thuê lại); 0 lượt thuê có `return_date` nhỏ hơn hoặc bằng `rental_date`; 1 065 cặp lượt thuê đã trả mà chồng nhau; `payment.rental_id`, `customer_id`, `staff_id`, `amount`, `payment_date` đều `NOT NULL`.
- Đọc từng truy vấn INV: logic nối, NULL, khoảng nửa mở, đơn vị.
- Đối chiếu AC, viewpoint, TC theo cả hai chiều: AC-1 → AC-11 đều có viewpoint; VP-01 → VP-25 ứng một một với TC-001 → TC-025; VP-26 → VP-28 là `scope=out` có lý do.

## Checklist

| Mã | Kết quả | Bằng chứng |
|---|---|---|
| CK-DB-01 | Đạt có điều kiện | Sáu INV có câu kiểm được, nguồn AC và Qn, truy vấn trả chỉ dòng vi phạm; truy vấn chỉ đọc bảng gốc. Điều kiện: D-07, D-08 |
| CK-DB-02 | Đạt có điều kiện | Khoá ngoại, `NOT NULL`, `CHECK` thiếu, trigger đều có VP. BVA chỉ dùng cho ngày và tiền (có thứ tự). Biên ngày không lấy từ requirement (D-03) |
| CK-DB-10 | Đạt | Mỗi INV ghi đơn vị đếm; INV-02 dùng `not exists`, INV-03, INV-04 nối nhiều-một, không nhân dòng. INV-06 chưa ghi lý do nối (D-08) |
| CK-DB-11 | Đạt | `spec-review.md` mục 4 ghi không áp (không có cột chữ do người dùng nhập) |
| CK-DB-21 | Đạt có điều kiện | Bảng phủ có mặt; ô ngoài phạm vi có lý do ở hai chỗ; còn ô "–" không lý do (D-10) |
| C-09 | Đạt có điều kiện | Quan sát O-xx tách khỏi INV; câu hỏi gắn O-xx. Điều kiện: D-03, D-11 |

## A. Phát hiện mới

| # | Vấn đề | Bằng chứng | Mức | Đề xuất |
|---|---|---|---|---|
| D-01 | Nhãn chốt HITL #1 và HITL #2 ghi trước review | `q-and-a.md`: `Chốt HITL #1` ngày 2026-12-23; `requirement.md`: "chốt ở HITL #1"; `casebook.md`: Trạng thái "Chốt HITL #1 (bất biến), Chốt HITL #2 (truy vấn)"; `data-plan.md`: `Chốt HITL #2`; mọi TC `status = approved`. `pipeline-database-sql.md` mục 5.1: cổng đứng sau bước và review; `run_tests.py --official` chỉ đọc nhãn (DB-20) | Lớn | Ghi `Chờ HITL #1` và trạng thái TC `draft` cho tới khi review đạt; điền nhãn sau khi sửa phát hiện Lớn. Nhãn tự ghi trước khi người duyệt thấy phát hiện làm cổng mất tác dụng |
| D-02 | AC-3 có hai câu không cùng phạm vi | `requirement.md` AC-3: câu đầu cấm mọi khoảng thuê chồng nhau (cả khoảng đã trả); câu sau chỉ bắt CSDL từ chối lượt thuê **mở** thứ hai. INV-01 kiểm mọi cặp chồng; TC-005 chỉ thử lượt mở. Bản chụp có 1 065 cặp đã trả chồng nhau (đếm), chưa có câu hỏi nào về chúng | Lớn | Thêm Q22 (blocking): CSDL có phải chặn cả lượt thuê đã trả làm chồng khoảng đã có không? Tách AC-3 thành hai AC (đối soát mọi cặp; ràng buộc cho lượt mở hay cho mọi khoảng). Nếu có, thêm VP và TC thử chèn lượt đã trả chồng nhau |
| D-03 | Biên ngày của AC-5 lấy từ phân vùng của bản chụp, thiếu biên trên của requirement | `viewpoint.csv` VP-13 và `test-cases.csv` TC-013 dùng 2026-07-31 và 2026-08-01 (ranh giới O-09), trong khi `requirement.md` AC-5 nói "tới ngày hiện tại" và `q-and-a.md` Q11 nói "không có hạn trên cố định". Requirement không nói ngày sau ngày hiện tại có bị chặn không, ai tạo phân vùng mới | Lớn | Thêm Q: thanh toán có ngày sau ngày hiện tại được ghi không; phân vùng mới do ai tạo. Biên của BVA lấy từ requirement: ngày mở, ngày hiện tại, ngày hiện tại cộng một ngày (theo câu trả lời). Điểm ở cuối phân vùng hiện có giữ làm ca đoán lỗi, không gọi là biên của requirement (C-09, CK-DB-02) |
| D-04 | AC-9 và vế "hai phiên cùng ghi trả" của AC-3 không có đối tượng đang test | `requirement.md` AC-9, AC-3; `spec-review.md` mục 1 không có function hay procedure nào làm "thuê rồi trả tiền". VP-09 và VP-20 chỉ thử câu SQL do test tự viết, nên chỉ kiểm hành vi của PostgreSQL, không có chỗ để lỗi của hệ thống hiện ra (C-02) | Lớn | Hoặc đưa vào requirement một đối tượng cụ thể (vd function thuê và trả tiền) do migration của đồ án cung cấp; hoặc ghi rõ hai VP là "hành vi engine, hồi quy", không tính vào độ phủ AC. Với vế "trả": yêu cầu CSDL từ chối đổi `return_date` đã có giá trị (trigger hay ràng buộc) để có thứ để test |
| D-05 | VP-08 nói một lỗi 40001, Q17 chấp nhận `23505`, `23P01`, `40001` | `viewpoint.csv` VP-08 so với `q-and-a.md` Q17. Nếu CSDL sửa bằng ràng buộc duy nhất thì mã lỗi có thể khác 40001 | Nhỏ | Sửa VP-08: "một phiên commit, phiên còn lại nhận một trong ba mã của Q17, đúng một lượt mở" |
| D-06 | AC-11 nói "mỗi pha lên, xuống, lên lại" nhưng VP-22 gộp hai pha thành một chu trình | `requirement.md` AC-11; `viewpoint.csv` VP-22 | Nhỏ | Tách VP-22 theo pha: 001 lên/xuống/lên, 002 lên/xuống/lên (xuống 002 trả cột về cho phép rỗng và trigger tương thích) |
| D-07 | Biên nửa mở của AC-3 không có viewpoint hay ca kiểm | `q-and-a.md` Q1: "trả và thuê lại cùng thời điểm là hợp lệ". Bản chụp có 0 cặp chạm nhau và 0 lượt thuê độ dài 0 (đếm), nên dữ liệu không chứng minh được truy vấn INV-01 xử lý đúng biên; VP không có | Nhỏ | Thêm VP: lượt thuê mới có `rental_date` bằng `return_date` của lượt trước không bị báo; truy vấn INV-01 cần đối chứng "không vi phạm" ở biên. Thêm câu hỏi nhỏ: `return_date` phải lớn hơn hay bằng `rental_date` (dữ liệu hiện có 0 ca vi phạm) |
| D-08 | INV-06 phụ thuộc múi giờ phiên và nối trong âm thầm | `casebook.md` INV-06: `r.rental_date + f.rental_duration * interval '1 day'` trên `timestamptz`; cộng khoảng ngày tính theo `TimeZone` của phiên. Q10 chốt UTC nhưng truy vấn không đặt. Nối `inventory`, `film` bằng `join` không ghi lý do (DB-09) | Nhỏ | Đặt múi giờ UTC trong khối kiểm (`at time zone 'UTC'` hoặc `set local timezone`); ghi lý do "khoá ngoại bảo đảm không mất dòng" cạnh phép nối |
| D-09 | Tham chiếu tới file không có trong repo; câu hỏi không phải câu hỏi requirement | `requirement.md` đầu file trỏ `docs/he-thong-duoc-test.md`; Q21 trỏ `docs/ke-hoach-kiem-thu.md`, `reviews/pm/20261223-kickoff.md`; `docs/` chỉ có `qa-kit/` (kiểm bằng liệt kê thư mục). Q21 là duyệt kế hoạch test, không phải câu hỏi về yêu cầu | Nhỏ | Tạo file hoặc bỏ tham chiếu; chuyển Q21 sang bảng "Cổng ủy quyền" |
| D-10 | Bảng phủ còn ô trống không lý do | `spec-review.md` mục 4: ô "–" của function và `inventory` cho cột Quyền (`EXECUTE` trên hai function) và Giao dịch không có lý do riêng; chú thích chung chỉ nói "không áp" | Nhỏ | Ghi lý do từng nhóm ô hoặc thêm TC `EXECUTE`; đưa phần chưa phủ (customer, staff, phí trễ, Q4 → Q7) vào mục "Cải tiến trong tương lai" |
| D-11 | Cả 21 câu trả lời là "Đồng ý đề xuất" của chính vai viết đề xuất; nhiều câu bác bỏ quan sát | `q-and-a.md`: Q4 → Q7, Q20 kết luận "không sai" cho O-05 → O-08, O-11 (vd O-06: 51 805 / 51 805 lượt thuê có nhân viên khác cửa hàng); Q8, Q11, Q12 là quy tắc tiền; Q19 ghi "`last_update` đổi ở mọi dòng là ngoại lệ đã biết" (căn cứ là hành vi quan sát, dù AC-4 đã suy ra được) | Nghi ngờ | Không chặn bước 1 vì chủ đồ án đã ủy quyền (bảng "Cổng ủy quyền"). Cách kiểm: người thật (PM, QA) xác nhận ít nhất Q5, Q6, Q8, Q11, Q12, Q19 trước lần chạy chính thức; ghi nhãn "Giả định" ở cột Trả lời và nối Q19 với AC-4 thay vì "ngoại lệ đã biết" |

## B. Thiếu sót

- Chưa có câu hỏi về ngày tương lai và người tạo phân vùng (D-03), về khoảng đã trả chồng nhau (D-02).
- Chưa có VP cho `EXECUTE` function và biên nửa mở (D-10, D-07).

## C. Không nhất quán giữa các file

- VP-08 và Q17 khác nhau về mã lỗi mong đợi (D-05).
- `requirement.md` ghi trạng thái "chốt ở HITL #1" khi review chưa xong (D-01).

## D. Sai kỹ thuật / sai chuẩn

- BVA áp đúng cho ngày và tiền (phân vùng có thứ tự); không áp BVA cho tập nhãn hay mã. Đạt, trừ biên ngày ở D-03.
- Bảng quyết định (VP-10, VP-23) có kết hợp chưa đủ, xem `review-test-impl.md` (M-10, M-09).

## E. Đề xuất quy trình

- `check_docs.py` nên bắt nhãn chốt HITL khi `reviews/review-<bước>.md` của bước đó chưa có.

## Việc cần làm trước khi sang bước sau

1. D-01 (gỡ nhãn chốt), D-02, D-03, D-04 (Lớn): thêm câu hỏi, sửa AC, rồi mới chốt.
2. D-05 → D-10 (Nhỏ): sửa cùng lượt.
3. D-11: người thật xác nhận trước lần chạy chính thức.

Kết luận: Đạt có điều kiện.

## Xử lý sau review

| # | Bên sửa xử lý | Ghi chú |
|---|---|---|
| D-01 → D-11 | Xem mục \"Xử lý phát hiện\" cuối file | |

## Xử lý phát hiện (lượt sửa của orchestrator, 2026-12-23)

| Mã | Xử lý |
|---|---|
| D-01 | Như I-01: nhãn `Chốt HITL #1` ghi sau lượt sửa |
| D-02 | Thêm Q22; AC-3 tách (a) dữ liệu không chồng, (b) CSDL chặn lượt mở thứ hai, (c) trả đồng thời |
| D-03 | Thêm Q23; TC-013 ghi biên 2026-07 / 2026-08 là biên cấu trúc dùng làm đầu vào, kỳ vọng từ AC-5 |
| D-04 | Requirement mục 2 ghi giới hạn; TC-009, TC-020 ghi "kiểm cách dùng engine"; báo cáo không tính hai TC này là bằng chứng về đối tượng của Pagila |
| D-05 | VP-08, TC-008 nhận cả ba mã của Q17 |
| D-06 | Tách VP-22 (pha 001) và VP-30 (pha 002); TC-022 chạy lên, xuống, lên theo từng pha |
| D-07 | Thêm VP-29; TC-006 thêm cặp trả và thuê lại cùng thời điểm trên dữ liệu sửa tạm |
| D-08 | INV-06 ghi múi giờ UTC và lý do của `INNER JOIN` |
| D-09 | Giữ Q21 ở mục non-blocking (quyết định duyệt kế hoạch theo CK-KICKOFF-17); file tham chiếu đã có |
| D-10 | Bảng phủ thêm lý do của từng ô "–" |
| D-11 | Ghi giới hạn và danh sách câu cần xác nhận (Q1, Q8, Q11, Q12, Q19, Q22) ở `q-and-a.md` |
