# Kế hoạch dữ liệu của feature example

Ba lớp dữ liệu của bộ test mẫu và cách mỗi lớp được dọn, để mọi lần chạy bắt đầu từ cùng bản chụp.

- **Feature**: `example`
- **Bản chụp**: Pagila (DS-01), Chinook (DS-02), số dòng ghim ở `db/snapshots.json`
- **Chốt HITL #2**: <ngày, người duyệt>

## Ba lớp

| Lớp (`data_layer`) | Dữ liệu | Dọn bằng | TC |
|---|---|---|---|
| `snapshot` | Bản sao của template cho lần chạy, chỉ đọc | Xoá bản sao cuối lần chạy | – |
| `transaction` | Dòng thêm, sửa trong giao dịch ngoài của fixture `pagila`, `chinook` | Rollback cuối mỗi test | TC-001 → TC-004 |
| `disposable` | CSDL dùng một lần cho test cần commit (đồng thời) | `DROP DATABASE … WITH (FORCE)` cuối test | TC-005, TC-006 |

- Lần chạy chỉ hợp lệ khi baseline (số dòng và hash nội dung mỗi bảng) sau bằng trước và không còn CSDL dùng một lần.
- Sequence không so (nextval không rollback).
- Migration mẫu `001_rental_channel` và TC-007 đã gỡ khi đồ án có migration riêng (`db/migrations/001`, `002` của feature `pagila-rental-payment`).
