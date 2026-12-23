# Triage: pagila-rental-payment

Phân loại kết quả của các lần chạy: lần nháp của bước 3 và lần chạy chính thức của bước 4, kèm quyết định HITL #3.

- **Lần chạy chính thức**: `run-20261223T114604Z` (commit `fad9a28`, `dirty` false), 2026-12-23 11:46–11:47 UTC
- **Môi trường**: PostgreSQL 18.7 (Debian 18.7-1.pgdg13+5), ảnh `pgvector/pgvector@sha256:63e9cea0…3d2d`; Pagila DS-01 SHA-256 `071ee940…` (schema); Python 3.12.10, psycopg 3.3.10, pytest 9.2.0
- **Người phân loại**: executor-sql (orchestrator); HITL #3 do orchestrator quyết theo ủy quyền

## 1. Lần nháp của bước 3 (không vào `run-results/`)

| Lần | Test | Kết quả | x/N | Baseline | Ghi |
|---|---|---|---|---|---|
| run-20261223T110935Z | 27 | 19 passed, 8 failed | 0/20, 20/20, 20/20 | = | Lần đầu; đối chứng âm INV-01, INV-03, INV-04 không chạy được (review M-01) |
| run-20261223T111911Z | 28 | 19 passed, 9 failed | 0/20, 20/20, 20/20 | = | TC-023 `script-issue`: dữ liệu test trùng chỉ mục duy nhất (rental_date, inventory_id, customer_id); sửa ở lần sau (vòng 1/2 của TC-023) |
| run-20261223T112038Z | 28 | 20 passed, 8 failed | 0/20, 20/20, 20/20 | = | Mọi đối chứng âm đỏ (6/6 bất biến) |
| run-20261223T114239Z | 29 | 21 passed, 8 failed | 0/20, 20/20, 20/20 | = | Sau review bước 3 lượt 1 |
| run-20261223T115020Z | 29 | 21 passed, 8 failed | 0/20, 20/20, 20/20 | = | Sau lần chính thức, kiểm `compare_draft.py`: khớp từng test |

## 2. Lần chạy chính thức

| Mục | Giá trị |
|---|---|
| Mã lần chạy | `run-20261223T114604Z` |
| Kết cục | `failed`, hợp lệ (`valid` true), mã thoát 1 |
| Test chạy / TC tự động hoá | 29 test / 25 TC (TC-001 có 2 test, TC-021 có 4 test tham số hoá); mọi TC có kết quả; 6 test của bộ mẫu `example` bị lọc theo `--feature`, không thuộc lần chạy |
| Đạt / đỏ | 21 passed, 8 failed, 0 skipped, 0 xfailed, 0 error |
| Baseline | Sau = trước ở mọi bảng và danh mục; không còn CSDL dùng một lần |
| x/N | TC-007 0/20; TC-008 20/20; TC-009 20/20 (N = 20, định trước) |
| Đối chứng âm | INV-01 → INV-06 đều có bản ghi đỏ (0 / ≥ 1 / 0); INV-02 ba nhánh. Với INV-01, INV-03, INV-04 bản ghi này là trên dữ liệu sửa tạm trong savepoint; trên dữ liệu gốc ba bất biến đỏ (2 908 / 5 / 14 665 dòng) |

Kết quả theo test đỏ (bằng chứng ở `run-results/run-20261223T114604Z.log`; chỉ ghi mã, không ghi dữ liệu cá nhân):

| TC | AC | Nhãn | Bằng chứng |
|---|---|---|---|
| TC-005 | AC-3 (b) | `real-bug` | Lượt thuê mở thứ hai trên cùng bản đĩa được ghi: 2 lượt mở |
| TC-007 | AC-3 (b) | `real-bug` (cùng nguyên nhân TC-005) | 0/20: mỗi lần cả hai phiên commit, không phiên nào nhận lỗi; 2 lượt mở |
| TC-006 | AC-3 (a) | `data-issue` | Đối chứng âm đỏ trên dữ liệu sửa tạm; dữ liệu gốc: 2 908 cặp lượt thuê chồng (`InvariantViolated`) |
| TC-013 | AC-5 | `real-bug` | `2026-08-01 00:00 UTC` và `now()` bị từ chối `23514` (không có phân vùng); 3 giá trị khác đúng mong đợi |
| TC-014 | AC-6 | `real-bug` | `-0.01` được ghi (lưu -0,01); 6 giá trị khác đúng, `1000.00`, `999.995` bị từ chối `22003` |
| TC-015 | AC-7 | `real-bug` | Phân vùng 2022-03 từ chối `23503` đúng; phân vùng 2026-01 nhận thanh toán với lượt thuê, khách, nhân viên không có |
| TC-017 | AC-8 | `data-issue` | Đối chứng âm đỏ; dữ liệu gốc: 5 thanh toán sai khách |
| TC-018 | AC-8 | `data-issue` | Đối chứng âm đỏ; dữ liệu gốc: 14 665 thanh toán sớm hơn ngày thuê |

- Không có `script-issue`, `env-issue` hay `spec-gap` ở lần chính thức. TC-008 (SERIALIZABLE): phiên sau nhận `40001` 20/20, đúng Q17.
- TC-009, TC-020 đạt; hai TC này kiểm cách dùng engine (requirement mục 2, review D-04), không phải đối tượng của Pagila.

## 3. Ứng viên bug và quyết định HITL #3

| Ứng viên | TC | Nhãn | Severity đề xuất | Lý do |
|---|---|---|---|---|
| Không chặn lượt thuê mở thứ hai trên cùng bản đĩa | TC-005, TC-007 | `real-bug` | High | Tồn kho sai: một bản đĩa ở tay hai khách; xảy ra cả khi hai phiên đồng thời |
| 49/55 phân vùng thanh toán thiếu khoá ngoại | TC-015 | `real-bug` | High | Ghi được thanh toán không thuộc lượt thuê, khách, nhân viên nào (tiền) |
| Không có phân vùng từ 2026-08-01 | TC-013 | `real-bug` | High | Chặn thu tiền ở ngày hiện tại |
| Nhận số tiền âm | TC-014 | `real-bug` | High | Ghi được dữ liệu sai về tiền |
| Lượt thuê chồng thời gian trong bản chụp | TC-006 | `data-issue` | Medium | Chất lượng dữ liệu; tồn kho lịch sử sai |
| Thanh toán sai khách trong bản chụp | TC-017 | `data-issue` | Critical | 5 dòng, một lượt thuê; tiền ghi cho sai khách |
| Thanh toán sớm hơn ngày thuê trong bản chụp | TC-018 | `data-issue` | Medium | Thời điểm sai, số tiền không sai |

### Quyết định HITL #3

- **Quyết định HITL #3**: 2026-12-23, orchestrator (chủ đồ án giao; PM+QA xác nhận sau)
- Bốn `real-bug` ghi thành BUG-01 → BUG-04, severity High như đề xuất; priority P1 (BUG-04 lên P1 theo review PM đóng đợt PM-C-02); trạng thái `Deferred`: dữ liệu mẫu không có đội sửa, test của bug giữ đỏ (kế hoạch 5.1).
- Ba `data-issue` ghi thành bug chất lượng dữ liệu BUG-05 → BUG-07: BUG-05 Medium P2, BUG-06 Critical P3 (tiền đã ghi cho sai khách; review B-03, PM-C-02), BUG-07 Medium P3; `Deferred`; không sửa bản chụp (chủ dữ liệu không có; sửa bản chụp làm lần chạy không còn so được với bản ghim). Bản sửa dữ liệu, nếu có, là câu hỏi riêng cho chủ đồ án (DB-21).
- Không đổi kỳ vọng, không đổi bất biến; không chạy lại lần chính thức.
- Giới hạn: cùng một vai (orchestrator) đề xuất, phân loại và duyệt; project-manager, qa-reviewer xem lại và, theo giao việc của chủ đồ án, xác nhận 2026-12-23 (dòng HITL #3 của bảng Cổng ủy quyền).

## Lịch sử thay đổi

| Ngày | Thay đổi | Lý do |
|---|---|---|
| 2026-12-23 | Tạo triage: 4 lần nháp, lần chính thức, quyết định HITL #3 | Bước 4, HITL #3 |
| 2026-12-23 | Test bị lọc của bộ mẫu, đối chứng âm trên dữ liệu sửa tạm, giới hạn của HITL #3, priority theo `defects.md` | Review executor E-01 → E-03, review defects B-02, B-03 |
| 2026-12-23 | Giới hạn của HITL #3: ghi đã xác nhận 2026-12-23 | Chủ đồ án giao project-manager, qa-reviewer xác nhận |
