# Nhật ký dùng AI (AI usage log)

Nhật ký dùng AI của đồ án: AI đã làm gì, sai ở đâu, người kiểm soát thế nào.

- **Công cụ**: Claude Code (orchestrator và agent theo bước trong một phiên; qa-reviewer, project-manager chạy là agent con độc lập); PostgreSQL 18.7 trong Docker, Python, pytest, psycopg; không dùng MCP
- **Số mục**: 7 (#1 → #7)
- **Cách ghi**: mỗi mục một dòng ở "Tổng hợp"; mục quan trọng có thêm phần "Chi tiết"

## Tổng hợp
| # | Ngày | Việc | AI đóng góp | Sai sót / rủi ro phát hiện | Kiểm soát của người |
|---|---|---|---|---|---|
| 1 | 2026-12-23 | Mở đồ án từ qa-agent-kit `v0.2.0-dev+37c4203`, topic database-sql | Copy kit bằng `kickoff-copy.mjs`, điền phiếu setup-env, bước 0: nạp Pagila, Chinook khớp bản ghim, 161 test đơn vị đạt với CSDL, `check_sql`, `check_docs` 0 lỗi, host lạ bị từ chối, nháp `example` 7/7 | Bước 0 chạy trước khi viết `intake.md` (đích đã có trong lời giao việc); máy kiểm tài liệu bắt 5 file CRLF do script ghi trên Windows; sửa một byte của file Chinook đã tải thì `load_snapshot.py` xoá file, tải lại và nạp đúng thay vì dừng (khác mô tả của pipeline; không nạp dữ liệu sai; ca checksum sai có trong test đơn vị) | Chủ đồ án ủy quyền HITL #0 → #3 cho orchestrator; PM + QA xác nhận sau đợt |
| 2 | 2026-12-23 | Bước 1, 2: requirement mô phỏng, câu hỏi, bất biến, TC | Khám phá chỉ đọc bằng `explore.py`, 13 quan sát O-01 → O-13 thành câu hỏi Q1 → Q23; AC-1 → AC-11, INV-01 → INV-06, 25 TC, kế hoạch dữ liệu | Review (agent con) có 12 phát hiện Lớn: nhãn cổng ghi trước review; đối chứng âm của bất biến mà bản chụp đã vi phạm không chạy được; biên ngày lấy từ phân vùng; AC-3 hai câu khác phạm vi | Một lượt sửa; nhãn cổng ghi lại sau lượt sửa; lượt sửa do orchestrator tự kiểm bằng máy kiểm và lần nháp, không có lượt soát độc lập thứ hai |
| 3 | 2026-12-23 | Bước 3: test, migration, lần nháp | 6 file test, migration 001 (mở rộng), 002 (thu hẹp); `compare_draft.py` cho CI; 3 lần nháp trước review bước 3 | Lần nháp 2 có lỗi script ở TC-023 (trùng chỉ mục duy nhất của dữ liệu test), sửa ở lần 3; truy vấn INV-02 chạy 33 s, viết lại bằng `LEFT JOIN` | Review bước 3 trước lần chạy chính thức |
| 4 | 2026-12-23 | Gỡ migration mẫu của code mẫu | Gỡ `001_rental_channel`, test và TC-007 của bộ mẫu để chuỗi migration của đồ án bắt đầu từ 001 | Test đơn vị của script cần `qa-runs/example/`, nên bộ mẫu còn lại giữ nguyên | Ghi ở `qa-runs/example/data-plan.md` |
| 5 | 2026-12-23 | Lần chính thức, HITL #3, bug report | Lần chính thức hợp lệ (29 test: 21 đạt, 8 đỏ), phân loại, BUG-01 → BUG-07, `repro.sql` chạy 2 lần mỗi bug bằng script tạm ngoài repo | Review defects: thiếu khối "Đọc nhanh", priority chép theo severity, repro thiếu trạng thái trước, SQLSTATE; RTM không có cột bug (`build_rtm.py` không đọc `defects.md`), không sửa vì đổi `code_hash` | Lượt sửa; review PM đóng đợt đổi BUG-04 lên P1, BUG-06 lên Critical |
| 6 | 2026-12-23 | CI trên GitHub | Commit test, chạy chính thức, commit kết quả, đẩy cùng lúc: `checks` và `gitleaks` xanh lần đầu | Nếu đẩy test trước lần chính thức thì CI đỏ (chưa có lần chính thức để so) | Thứ tự commit ghi ở kế hoạch 5.3 |
| 7 | 2026-12-23 | Bài học về `code_hash` và `compare_draft.py` | Script CI (`compare_draft.py`) và mọi sửa code phải xong trước lần chính thức; review cuối và PM chỉ sửa tài liệu | Review dùng kết luận "Đạt có điều kiện" không có trong ba kết luận của qa-reviewer | Ghi thành bài học cho kit |
| 8 | 2026-12-23 | Xác nhận cổng ủy quyền sau đợt | project-manager quyết, qa-reviewer kiểm sáu câu Q1, Q8, Q11, Q12, Q19, Q22 theo bằng chứng của lần chính thức; điền ngày bốn cổng, sửa báo cáo, kế hoạch, README; không đổi test, không chạy lại | Công thức hạn trả của Q19 dựa vào `TimeZone` của máy chủ, migration không ghim; ghi thành việc đợt sau vì sửa `db/` đổi `code_hash` | Chủ đồ án giao project-manager, qa-reviewer xác nhận thay mình |

## Chi tiết

### #2: đối chứng âm khi bản chụp đã vi phạm bất biến

- Fixture `neg` dừng ở bước 1 khi truy vấn vi phạm có dòng trên dữ liệu, nên câu phá của INV-01, INV-03, INV-04 không bao giờ chạy.
- Cách xử lý: test sửa tạm các dòng vi phạm trong một savepoint (câu sửa viết trong test), chạy `neg` trên dữ liệu đã sửa, rollback, rồi chạy `neg` trên dữ liệu của lần chạy. Đối chứng âm có bản ghi đỏ; kết quả trên bản chụp vẫn là của dữ liệu gốc.

## Lịch sử thay đổi

| Ngày | Thay đổi | Lý do |
|---|---|---|
| 2026-12-23 | Tạo nhật ký, mục #1 → #4 | Mở đồ án |
| 2026-12-23 | Thêm #5 → #7; kết luận ca kiểm âm của bước 0 | Review cuối F-03, F-08 |
| 2026-12-23 | Thêm #8 | Xác nhận cổng ủy quyền |
