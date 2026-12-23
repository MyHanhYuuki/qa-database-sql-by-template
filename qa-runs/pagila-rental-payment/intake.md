# Tiếp nhận yêu cầu test: pagila-rental-payment

Phiếu tiếp nhận của feature đầu tiên: kiểm thử luồng thuê và thanh toán của bộ dữ liệu mẫu Pagila nạp vào PostgreSQL cục bộ.

- **Người yêu cầu**: chủ đồ án, 2026-12-23
- **Topic**: `database-sql` (lý do ở mục 3)
- **Trạng thái**: đã chốt
- **Chốt HITL #0**: 2026-12-23, orchestrator (chủ đồ án giao; PM+QA xác nhận sau)

## 1. Yêu cầu nguyên văn

Tóm lược lời giao việc của chủ đồ án (không chép nguyên văn lời trong phiên chat):

- Kiểm thử luồng thuê và thanh toán của Pagila: function `film_in_stock`, `inventory_held_by_customer`, trigger `last_updated`, bảng `payment` chia phân vùng, cùng một migration mở rộng / thu hẹp do đồ án tự viết (lên, xuống, lên lại).
- Chinook chỉ dùng trong test mẫu của code mẫu, không thành feature.
- Số bất thường đã thấy trên dữ liệu mẫu là câu hỏi requirement ở bước 1, không phải bug; oracle lấy từ requirement, không từ dữ liệu.
- Chủ đồ án giao HITL #0 → #3 cho orchestrator; project-manager và qa-reviewer xác nhận sau đợt (đã xác nhận 2026-12-23, bảng Cổng ủy quyền của `q-and-a.md`).

## 2. Nguồn đã kiểm kê

| Nguồn | Có gì | Mức đọc | Dùng cho |
|---|---|---|---|
| `pagila-schema.sql`, `pagila-data.sql` tại commit ghim (DS-01) | Định nghĩa bảng, ràng buộc, function, trigger, phân vùng; dữ liệu giả | Đọc đủ phần trong phạm vi (catalog qua `explore.py`) | Đối tượng được test, khám phá chỉ đọc |
| README và `LICENSE.txt` của Pagila tại commit ghim | Giấy phép PostgreSQL License, nguồn gốc Sakila | Đọc đủ | Giấy phép, README đồ án |
| `docs/qa-kit/setup-env-database-sql.md` | Ví dụ của topic: ảnh, digest, vai, baseline | Đọc đủ | Nháp setup-env (mục 11) |
| Ghi chú thăm dò môi trường của kit (số đếm bất thường) | Số đếm bất thường của bản chụp, đếm lại ở bước 1 thành O-01 → O-13 | Chỉ dùng số, không dùng kết luận | Câu hỏi bước 1 (`q-and-a.md` Q1 → Q23) |

- Pagila không có đặc tả nghiệp vụ chính thức: không có tài liệu nói lượt thuê, thanh toán phải thoả gì. Đồ án viết requirement mô phỏng (`requirement/requirement.md`), nguồn của bất biến là requirement đó và câu trả lời `Qn` của vai PM.

## 3. Tóm tắt

- **Đối tượng**: bảng `rental`, `inventory`, `payment` (55 phân vùng theo tháng); function `film_in_stock`, `inventory_held_by_customer` (gọi `inventory_in_stock`); trigger `last_updated` trên `rental`, `inventory`; migration của đồ án thêm hạn trả `rental.due_date`.
- **Loại kiểm**: ràng buộc, logic trong CSDL, truy vấn đối soát, giao dịch, đồng thời, migration, quyền của vai test.
- **Topic**: `database-sql`, vì đối tượng là CSDL quan hệ; không có giao diện hay API.

## 4. Nguồn spec

- Không có spec của sản phẩm; requirement mô phỏng do đồ án viết, vai PM trả lời câu hỏi kèm giả định ghi rõ (`q-and-a.md`).

## 5. Phạm vi

- **Trong phạm vi**: các đối tượng ở mục 3; dữ liệu của bản chụp DS-01 như nó có.
- **Đọc làm tham chiếu**: `customer`, `staff`, `film`, `store` chỉ được đọc làm bảng cha (INV-02, INV-03, INV-06); không kiểm ràng buộc hay dữ liệu riêng của chúng.
- **Ngoài phạm vi**: tối ưu truy vấn sâu (chỉ đọc `EXPLAIN`); sao lưu, khôi phục; phần `film_embedding` (vector); bảng `customer`, `staff`, `store` ngoài vai tham chiếu; `rewards_report`, `get_customer_balance`; Chinook.

## 6. Đích được phép

| Đích | Vai trò | Ghi |
|---|---|---|
| `postgresql://127.0.0.1:55432` | PostgreSQL của đồ án (`docker-compose.yml`), từ máy; CI ánh xạ service về cùng cổng | Có trong `qa-targets.json` |

- Mọi host, cổng khác bị script từ chối trước khi kết nối (DB-14). Không có CSDL thật hay dùng chung.
- Lệnh ghi, phá huỷ chỉ trên bản sao dùng một lần sao từ template.

## 7. Ghi chú của người yêu cầu

| Mã | Ghi chú | Loại | Chỗ kiểm |
|---|---|---|---|
| RN-01 | Số bất thường trên dữ liệu mẫu là câu hỏi requirement, không phải bug; oracle từ requirement | Ràng buộc | `q-and-a.md` Q1 → Q8, Q20, Q22; `spec-review.md` mục 3 |
| RN-02 | Chinook chỉ ở test mẫu của code mẫu | Phạm vi | Mục 5 |
| RN-03 | Repo công khai, một tác giả commit cố định, không ghi tên công cụ AI vào commit | Ràng buộc | Cổng commit |
| RN-04 | Không tải lên host công khai; dữ liệu mẫu tải theo URL ghim, kiểm SHA-256, không commit | Ràng buộc | `db/snapshots.json`, `.gitignore` |
| RN-05 | Một migration mở rộng / thu hẹp của đồ án, lên, xuống, lên lại | Trọng tâm | AC-11, VP-22 → VP-25, VP-30 |

## 8. Xung đột

- Không có.

## 9. Giả định, rủi ro sơ bộ

- **Giả định**: requirement là bản mô phỏng của đồ án; mọi kết luận "bug" là so với requirement này, không phải lỗi được tác giả Pagila công nhận.
- **Rủi ro sản phẩm**: tiền (thanh toán sai khách, sai ngày, số âm, mồ côi); tồn kho (một bản đĩa ở tay hai khách); thanh toán bị từ chối khi phân vùng không phủ ngày hiện tại.
- **Rủi ro dự án**: dữ liệu mẫu vi phạm chính các quy tắc nghiệp vụ, nên nhiều test đỏ vì dữ liệu; oracle dễ bị suy từ dữ liệu (C-09). Không thấy câu ra lệnh lạ trong tài liệu nguồn (C-50).

## 10. Câu hỏi mở

- Không còn câu blocking ở HITL #0; câu hỏi về bất biến ở `q-and-a.md` mục "Bước 1".

## 11. Nháp setup-env

Giá trị đã chép vào cột **Giá trị** của `docs/qa-kit/setup-env-database-sql.md`.

## 12. Mục thêm của topic

```
Bản chụp: [DS-01 | Pagila, commit 6ea53f8 (pagila-v4.1.2) | URL ghim ở db/snapshots.json | SHA-256 071ee940…, a88efa94… | PostgreSQL License | dữ liệu giả: có]
Đích: [127.0.0.1:55432 | vai nạp, migration: postgres | vai test: qa_test (LOGIN, CREATEDB, không superuser)]
Test phá huỷ: [orchestrator theo ủy quyền | chỉ trên CSDL dùng một lần]
```

## Lịch sử thay đổi

| Ngày | Thay đổi | Lý do |
|---|---|---|
| 2026-12-23 | Tạo phiếu tiếp nhận | `[0a]` |
| 2026-12-23 | Mức đọc nguồn, RN-01 → RN-05, bảng đọc làm tham chiếu; ghi mốc `Chốt HITL #0` sau review và lượt sửa; người duyệt test phá huỷ là orchestrator, chủ đồ án xác nhận sau đợt | Review intake I-01 → I-06 |
| 2026-12-23 | Mục 1: ghi cổng ủy quyền đã xác nhận | Chủ đồ án giao project-manager, qa-reviewer xác nhận |
