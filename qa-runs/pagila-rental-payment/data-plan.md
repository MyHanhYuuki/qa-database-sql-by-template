# Kế hoạch dữ liệu: pagila-rental-payment

Ba lớp dữ liệu của feature, cách cô lập, luật cho cột đổi theo trigger và test phá huỷ, để mọi lần chạy bắt đầu từ cùng bản chụp.

- **Feature**: `pagila-rental-payment`
- **Bản chụp**: DS-01 Pagila, 16 bảng gốc, 122 209 dòng (số dòng ghim ở `db/snapshots.json`)
- **Chốt HITL #2**: 2026-12-23, orchestrator (chủ đồ án giao; PM+QA xác nhận sau)

## 1. Ba lớp

| Lớp (`data_layer`) | Dữ liệu | Cô lập, dọn | TC |
|---|---|---|---|
| `snapshot` | Bản sao của template cho lần chạy, test chỉ đọc | Không ghi; bản sao xoá cuối lần chạy | TC-001, TC-003 |
| `transaction` | Dòng test thêm, sửa trong giao dịch ngoài của fixture `pagila` | Rollback cuối mỗi test; thao tác dự kiến lỗi bọc savepoint (`with pagila.transaction()`) | TC-002, TC-004 → TC-006, TC-010 → TC-021 |
| `disposable` | CSDL `qa_tmp_…` sao từ template cho test cần commit (đồng thời, migration) | `DROP DATABASE … WITH (FORCE)` cuối test (fixture `disposable`) | TC-007 → TC-009, TC-022 → TC-025 |

- Dữ liệu test tạo luôn lấy khoá từ bản sao lúc chạy (bản đĩa đang sẵn, khách, nhân viên có thật), không ghim mã của dữ liệu mẫu trong câu kiểm (DB-08).
- Giá trị ngoài miền dữ liệu gốc dùng cho đối chứng âm: `rental_id` lớn hơn mọi lượt thuê, số tiền âm, `due_date` lệch một ngày (DB-03).

## 2. Test đồng thời

| TC | Mức cô lập | Thứ tự thao tác | Timeout | N |
|---|---|---|---|---|
| TC-007 | READ COMMITTED | A đọc `inventory_in_stock`, B đọc, A thêm, A commit, B thêm, B commit | `lock_timeout` 5 s mỗi phiên | 20 |
| TC-008 | SERIALIZABLE | A đếm lượt mở, B đếm, A thêm, A commit, B thêm, B commit; B bị từ chối với 23505 / 23P01 / 40001 (Q17) | `lock_timeout` 5 s | 20 |
| TC-009 | READ COMMITTED | A cập nhật trả (giữ khoá dòng), B cập nhật trả (chờ khoá, luồng riêng), A commit, B kiểm lại điều kiện | `lock_timeout` 5 s | 20 |

- Mỗi lần lặp dùng một bản đĩa đang sẵn khác nhau trong cùng CSDL dùng một lần; hai phiên dùng hai khách khác nhau, nên lỗi `23505` không thể đến từ chỉ mục duy nhất sẵn có; kết quả báo x/N, không chạy thêm (DB-06; C-49).
- Mỗi phiên đặt thêm `statement_timeout` 15 s; luồng của phiên B ở TC-009 có thời hạn `join` 10 s (review M-12).

## 3. Luật cho cột đổi theo trigger

- Migration 001 điền `due_date` bằng `UPDATE` trên `rental`, trigger `last_updated` đặt `last_update` của mọi dòng bằng thời điểm của migration; bước xuống không trả lại giá trị cũ.
- Luật so V0' với V0 (TC-022): số dòng mọi bảng và băm của `rental` không có cột `last_update` phải bằng V0; băm có cột `last_update` phải khác, và `last_update` khác ở đúng mọi dòng. Không loại cột âm thầm (DB-07, DB-17).
- Lần chạy chính thức: migration chỉ chạy trên CSDL dùng một lần, bản sao của lần chạy không đổi, nên baseline sau = trước không cần ngoại lệ.

## 4. Test phá huỷ

| Việc | TC | Nơi chạy | Người duyệt |
|---|---|---|---|
| Migration lên, xuống (đổi cấu trúc `rental`) | TC-022 → TC-025 | CSDL dùng một lần | orchestrator theo ủy quyền (Q19); xác nhận 2026-12-23 (chủ đồ án giao PM, QA xác nhận; review M-13) |
| `DROP DATABASE` bản sao dùng một lần | TC-007 → TC-009, TC-022 → TC-025 | CSDL dùng một lần | như trên |

## Lịch sử thay đổi

| Ngày | Thay đổi | Lý do |
|---|---|---|
| 2026-12-23 | Tạo kế hoạch dữ liệu | Bước 2 |
| 2026-12-23 | Mã từ chối của TC-008 theo Q17; `statement_timeout`; nhãn `Chốt HITL #2` ghi sau review và lượt sửa | Review test-impl M-00, M-04, M-12 |
| 2026-12-23 | Người duyệt test phá huỷ: ghi đã xác nhận | Chủ đồ án giao project-manager, qa-reviewer xác nhận |
