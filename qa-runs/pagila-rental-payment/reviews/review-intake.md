# Review: intake, pagila-rental-payment

Biên bản review bước `[0a]` tiếp nhận của feature pagila-rental-payment.

- **Ngày · Reviewer**: 2026-12-23 · qa-reviewer
- **Phiên bản soát**: trước commit đầu
- **Kết luận**: Đạt có điều kiện. Không có lỗi làm hỏng bước sau; còn hai điểm Lớn về cổng HITL và nguồn tham chiếu cần sửa trước khi chốt HITL #0 thật.
- **Số phát hiện**: Nghiêm trọng 0, Lớn 2, Nhỏ 4, Nghi ngờ 1
- **Phạm vi · Nguồn đối chiếu**: `intake.md`, `q-and-a.md` (mục Tiếp nhận, Cổng ủy quyền), `db/snapshots.json`, `qa-targets.json`, `pipeline-database-sql.md` mục 4, 5

## Phạm vi và cách kiểm

- Chạy `check_docs.py pagila-rental-payment`: 0 lỗi, 0 cảnh báo.
- Đối chiếu SHA-256, commit ghim trong `intake.md` mục 12 với `db/snapshots.json`: khớp (commit `6ea53f8`, `071ee940…`, `a88efa94…`).
- Đối chiếu đích `127.0.0.1:55432` với `qa-targets.json`: khớp.
- Đếm lại trên bản chụp (truy vấn chỉ đọc): 55 phân vùng, 6 phân vùng có khoá ngoại, 4 581 bản đĩa, 2 cửa hàng, trigger `last_updated` trên 15 bảng (rental, inventory và 13 bảng khác). Mọi số trong `intake.md` mục 3 khớp.

## Checklist

| Mã | Kết quả | Bằng chứng |
|---|---|---|
| CK-INT-01 | Đạt có điều kiện | Giả định có nhãn ở mục 9; mục 1 là lời tóm lược, không nguyên văn (xem I-04) |
| CK-INT-02 | Không đạt | Bảng kiểm kê không có cột mức đọc; thiếu nguồn đã dùng (I-02, I-03) |
| CK-INT-03 | Đạt | Đích cục bộ, có trong `qa-targets.json`, chưa có request trước HITL #0 |
| CK-INT-04 | Đạt | Mục 8 không có xung đột; không thấy tài liệu nguồn nào mâu thuẫn nhau |
| CK-INT-05 | Không đạt | Mục 7 là gạch đầu dòng, không có mã `RN-nn`, loại, chỗ kiểm (I-04) |
| CK-INT-06 | Đạt | Không chép bí mật; oracle không lấy từ code (mục 2 ghi rõ) |
| CK-INT-07 | Đạt có điều kiện | Mục "Tiếp nhận" của `q-and-a.md` không có câu hỏi; nhưng người duyệt test phá huỷ do chính orchestrator trả lời (I-05) |
| CK-DB-13 | Đạt | URL ghim, SHA-256, giấy phép có; dữ liệu giả; không file tải về trong repo |
| CK-DB-14 | Đạt | Đích chỉ `127.0.0.1`; lệnh ghi chỉ trên CSDL dùng một lần |

## A. Phát hiện mới

| # | Vấn đề | Bằng chứng | Mức | Đề xuất |
|---|---|---|---|---|
| I-01 | Nhãn `Chốt HITL #0` và trạng thái "đã chốt" đã ghi trước lượt review này | `intake.md` dòng đầu: Trạng thái đã chốt, Chốt HITL #0 ngày 2026-12-23; `pipeline-database-sql.md` mục 5.1: HITL #0 đứng sau `[0a]` và review. Nhãn là mốc máy đọc của `run_tests.py --official` (DB-20) | Lớn | Đổi thành `Chờ HITL #0` tới khi review này xong và các điểm Lớn đã xử lý; ghi nhãn lại sau đó. Cùng cách với HITL #1, #2 (xem review test-design, test-impl) |
| I-02 | Nguồn tham chiếu không tồn tại trong repo | `intake.md` mục 2 và `requirement.md` đầu file trỏ `docs/he-thong-duoc-test.md`; `q-and-a.md` Q21 trỏ `docs/ke-hoach-kiem-thu.md` và `reviews/pm/20261223-kickoff.md`. Thư mục `docs/` chỉ có `qa-kit/` (kiểm bằng liệt kê thư mục). `check_docs.py` không bắt link kiểu này | Lớn | Tạo file hoặc bỏ tham chiếu. Q21 yêu cầu duyệt một kế hoạch chưa có thật thì không duyệt được |
| I-03 | Bảng kiểm kê nguồn thiếu cột mức đọc và lý do; số liệu cũ | `intake.md` mục 2: hàng "Ghi chú thăm dò" nói "6 nhóm số bất thường" và "Q1 → Q8"; thực tế `spec-review.md` có O-01 → O-13 và `q-and-a.md` có Q1 → Q21 | Nhỏ | Thêm cột "Mức đọc" và "Lý do"; sửa thành O-01 → O-13, Q1 → Q21 (CK-INT-02) |
| I-04 | Ghi chú người yêu cầu không theo dạng `RN-nn` | `intake.md` mục 7 có hai gạch đầu dòng (tác giả commit, không tải lên host công khai); mục 1 chỉ tóm lược. Khung `template-intake-core.md` đòi `RN-nn`, loại, chỗ kiểm | Nhỏ | Chuyển thành RN-01, RN-02 kèm loại và chỗ kiểm (CK-INT-05) |
| I-05 | Người duyệt test phá huỷ là chính orchestrator | `intake.md` mục 12: "orchestrator theo ủy quyền"; `pipeline-database-sql.md` mục 5.1: chủ dữ liệu duyệt. Rủi ro thấp vì chỉ chạy trên CSDL dùng một lần | Nhỏ | Giữ ủy quyền nhưng ghi giới hạn: chỉ CSDL dùng một lần, danh sách TC ở `data-plan.md` mục 4; chủ đồ án xác nhận sau |
| I-06 | Phạm vi nói "luồng thuê và thanh toán" nhưng ngoài phạm vi loại bảng `customer`, `staff`, `store` trong khi bất biến INV-02 và INV-03 đọc `customer`, `staff` | `intake.md` mục 5; `casebook.md` INV-02 | Nhỏ | Ghi thêm: bảng tham chiếu chỉ được đọc làm đích khoá ngoại, không test hành vi riêng |
| I-07 | Toàn bộ quyết định HITL #0 do cùng một vai ra và xác nhận; ngày xác nhận của chủ đồ án để trống (hạn 2026-12-30) | `q-and-a.md` bảng "Cổng ủy quyền" | Nghi ngờ | Không chặn bước 1. Cách kiểm: trước lần chạy chính thức, kiểm ô "Ngày xác nhận" đã điền; nếu chủ đồ án đổi đích hay phạm vi thì mở lại cổng |

## B. Thiếu sót

- Không có mục ghi bằng chứng cho phép của đích ngoài "có trong `qa-targets.json`": chấp nhận được vì đích do chính đồ án dựng (CK-INT-03 Đạt).

## C. Không nhất quán giữa các file

- `intake.md` mục 2 ghi Q1 → Q8, `q-and-a.md` có Q1 → Q21 (I-03).
- `intake.md` ghi "6 nhóm số bất thường", `spec-review.md` ghi 13 quan sát (I-03).

## D. Sai kỹ thuật / sai chuẩn

- Không có.

## E. Đề xuất quy trình

- `check_docs.py` nên cảnh báo đường dẫn `docs/...` hay `reviews/...` trong tài liệu feature mà file không tồn tại (gợi ý cho kit).

## Việc cần làm trước khi sang bước sau

1. I-01: bỏ nhãn chốt cho tới khi review xong. I-02: tạo hoặc bỏ các tham chiếu.
2. I-03, I-04, I-05, I-06: sửa văn bản.
3. I-07: kiểm trước lần chạy chính thức.

Kết luận: Đạt có điều kiện.

## Xử lý sau review

| # | Bên sửa xử lý | Ghi chú |
|---|---|---|
| I-01 → I-07 | Xem mục \"Xử lý phát hiện\" cuối file | |

## Xử lý phát hiện (lượt sửa của orchestrator, 2026-12-23)

| Mã | Xử lý |
|---|---|
| I-01 | Nhãn `Chốt HITL #0` ghi lại sau review và lượt sửa; lịch sử của `intake.md` ghi rõ |
| I-02 | Đã tạo `docs/he-thong-duoc-test.md`, `docs/ke-hoach-kiem-thu.md`; review PM ở `reviews/pm/20261223-kickoff.md` |
| I-03 | Bảng nguồn thêm cột mức đọc; tham chiếu đổi thành O-01 → O-13, Q1 → Q23 |
| I-04 | Ghi chú người yêu cầu thành RN-01 → RN-05 có loại và chỗ kiểm |
| I-05 | Ghi giới hạn ở `q-and-a.md` (đoạn dưới bảng Cổng ủy quyền), `data-plan.md` mục 4 |
| I-06 | `intake.md` mục 5 thêm dòng bảng đọc làm tham chiếu |
| I-07 | Giữ: ngày xác nhận của chủ đồ án điền sau đợt, nêu ở báo cáo hoàn tất |
