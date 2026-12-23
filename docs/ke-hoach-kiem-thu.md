# Kế hoạch kiểm thử và họp khởi động (Test kickoff)

Kế hoạch kiểm thử cơ sở dữ liệu của luồng thuê và thanh toán trên bộ dữ liệu mẫu Pagila nạp vào PostgreSQL cục bộ, bằng SQL, pytest và psycopg, theo qa-agent-kit topic `database-sql`.

- **Phiên bản**: 1.0 · 2026-12-23
- **Người duyệt**: chủ đồ án · **Trạng thái**: đã duyệt ngày 2026-12-23 ở HITL #1 (ủy quyền cho orchestrator, Q21 và bảng Cổng ủy quyền của `qa-runs/pagila-rental-payment/q-and-a.md`; PM + QA xác nhận sau đợt)
- **Phạm vi**: Pagila DS-01 trên PostgreSQL 18.7, feature `pagila-rental-payment`
- **Khung**: ISO/IEC/IEEE 29119-3 (mẫu Test Plan), rút gọn; `docs/qa-kit/template-test-plan-core.md`
- **Liên quan**: `docs/qa-kit/glossary-core.md`, `docs/qa-kit/glossary-database-sql.md` · `docs/he-thong-duoc-test.md`

## 1. Bối cảnh và mục tiêu kiểm thử

- Đồ án học và trình diễn kiểm thử CSDL quan hệ: bất biến nghiệp vụ có nguồn, oracle độc lập, đối chứng âm, test cô lập, đồng thời, migration.
- Mục tiêu: trả lời luồng thuê và thanh toán có giữ đúng tồn kho và tiền theo requirement mô phỏng (AC-1 → AC-11) không, bằng một lần chạy chính thức hợp lệ, có bằng chứng tái hiện được.

## 2. Hệ thống được test và tính năng

- Pagila (commit ghim, PostgreSQL License) nạp vào PostgreSQL 18.7 trong Docker; chi tiết ở `docs/he-thong-duoc-test.md`.
- Tính năng: `rental`, `inventory`, `payment` (55 phân vùng), `film_in_stock`, `inventory_held_by_customer`, trigger `last_updated`, migration hạn trả của đồ án.
- Pagila không có đặc tả nghiệp vụ: requirement là ticket mô phỏng, vai PM trả lời câu hỏi kèm giả định (`q-and-a.md`).

## 3. Phân tích rủi ro và chiến lược theo tính năng

| Rủi ro sản phẩm | Khả năng | Ảnh hưởng | Mức | Chiến lược |
|---|---|---|---|---|
| Một bản đĩa ở tay hai khách | Cao (không có ràng buộc) | Cao (tồn kho) | Cao | Ràng buộc, đối soát INV-01, đồng thời ×20 ở hai mức cô lập |
| Thanh toán mồ côi, âm, sai khách, sai ngày | Cao (6/55 phân vùng có khoá ngoại, không `CHECK`) | Cao (tiền) | Cao | Biên, phân vùng tương đương, đối soát INV-02 → INV-05 kèm đối chứng âm |
| Không ghi được thanh toán ở ngày hiện tại | Cao (phân vùng hết 2026-07) | Cao (chặn thu tiền) | Cao | Biên ngày theo phân vùng |
| Hàm tồn kho trả sai | Trung bình | Cao | Cao | Oracle độc lập trên các phân vùng đầu vào, chuyển trạng thái |
| Migration mất, sai dữ liệu, khoá bảng lâu | Trung bình | Cao | Cao | Lên / xuống / lên từng pha, băm, `lock_timeout` |
| `last_update` sai | Thấp | Trung bình | Thấp | Bảng quyết định 7 luật |

## 4. Phạm vi trong và ngoài

- **Trong**: đối tượng ở mục 2; ràng buộc, logic trong CSDL, đối soát, giao dịch, đồng thời, migration, quyền của vai test.
- **Ngoài**: tối ưu truy vấn sâu, sao lưu / khôi phục, phần vector, `get_customer_balance`, `rewards_report`, trạng thái khách, phí trễ hạn; Chinook (chỉ ở test mẫu).

## 5. Cách tiếp cận

- Pipeline `[0a]` → `[9]` của `docs/qa-kit/pipeline-database-sql.md`; qa-reviewer, project-manager là agent con độc lập.
- Oracle: truy vấn vi phạm (0 dòng là đạt) có đối chứng âm đã đỏ (DB-03); kỳ vọng của function bằng truy vấn độc lập trên bảng gốc (DB-19). Số đếm trên dữ liệu mẫu chỉ là quan sát và câu hỏi (C-09).
- Kỹ thuật: phân vùng tương đương, giá trị biên (chỉ cho miền có thứ tự: ngày, tiền), bảng quyết định (trigger, migration), chuyển trạng thái (vòng đời lượt thuê, các pha của migration), đoán lỗi (ràng buộc thiếu).
- Cô lập: ba lớp dữ liệu ở `data-plan.md`; baseline sau bằng trước ở mọi lần chạy (DB-17).

### 5.1 Quản lý bug: severity và priority

| Severity | Nghĩa ở đồ án này |
|---|---|
| Critical | Mất hay sai tiền đã ghi, mất dữ liệu không khôi phục được |
| High | Ghi được dữ liệu sai về tiền, tồn kho; chặn một thao tác chính (thu tiền) |
| Medium | Sai dữ liệu không liên quan tiền, có cách tránh |
| Low | Sai nhỏ, không ảnh hưởng quyết định |

- Priority do chủ đồ án đặt (đợt này: orchestrator theo ủy quyền), tách khỏi severity. Dữ liệu mẫu không có đội sửa: bug giữ `Deferred` có quyết định ở HITL #3 (pipeline mục 9).
- Vi phạm của bản chụp là `data-issue`, ghi thành bug chất lượng dữ liệu, không sửa bản chụp.

### 5.2 Cỡ mẫu và số lần lặp

- Test đồng thời: N = 20 mỗi kịch bản, định trước, báo x/N (DB-06).
- Một lần chạy chính thức; không chạy lại để lấy lần đẹp (executor-sql).

## 6. Môi trường và dữ liệu test

- PostgreSQL 18.7 + pgvector, ảnh ghim digest, cổng `127.0.0.1:55432`; Python 3.12, pytest 9.2.0, psycopg 3.3.10 (khoá hash).
- Dữ liệu: DS-01 tải theo URL ghim, kiểm SHA-256; không commit.

### 6.1 Giới hạn tác động lên hệ thống được test

- Chỉ đích ở `qa-targets.json`; lệnh ghi, migration chỉ trên bản sao dùng một lần; không host công khai nào nhận tải.

## 7. Tiêu chí bắt đầu, kết thúc, tạm dừng

- **Bắt đầu lần chạy chính thức**: ba nhãn cổng đã điền; `check_sql.py`, `check_docs.py` 0 lỗi; mọi đối chứng âm đã đỏ ở lần nháp; baseline nháp khớp; review bước 3 không còn Nghiêm trọng / Lớn.
- **Kết thúc**: định nghĩa xong nhóm 1 của `docs/qa-kit/pipeline-database-sql.md` mục 11; RTM sinh từ lần chính thức; báo cáo hoàn tất có bảng phủ và "Cải tiến trong tương lai"; CI xanh.
- **Tạm dừng**: baseline lệch, `env-issue`, template bẩn: xử lý nguyên nhân rồi chạy lần mới.

## 8. Lịch và sản phẩm bàn giao

| Mốc | Sản phẩm |
|---|---|
| Bước 0–2 | Môi trường, requirement, bất biến, TC, kế hoạch dữ liệu |
| Bước 3 | Test, migration, lần nháp |
| Bước 4–7 | Lần chạy chính thức, `triage.md`, `defects.md`, `rtm.md` |
| Bước 8–9 | Review cuối, review PM, báo cáo hoàn tất, README |

## 9. Vai trò và trách nhiệm (RACI rút gọn)

| Việc | Chủ đồ án | Orchestrator (AI) | Agent theo bước (AI) | qa-reviewer, project-manager (AI) |
|---|---|---|---|---|
| Đích, bản chụp | A | R | – | C |
| Requirement, bất biến, câu trả lời Qn | A | R (vai PM theo ủy quyền) | R (test-design) | C |
| TC, kế hoạch dữ liệu, test phá huỷ | A | R | R (test-impl) | C |
| Test, chạy, phân loại | I | A | R (script-gen-sql, executor-sql) | C |
| Bug, severity | A | R | R (bug-reporter) | C |
| Commit, push | A | R | – | C |

## 10. Giao tiếp và điểm duyệt (HITL)

| Điểm duyệt | Sau bước | Đầu vào | Người quyết | Đầu ra |
|---|---|---|---|---|
| HITL #0 | `[0a]` | `intake.md` | orchestrator theo ủy quyền | `Chốt HITL #0` |
| HITL #1 | `[1]` | requirement, `casebook.md` bất biến, kế hoạch này | orchestrator theo ủy quyền (vai PM) | `Chốt HITL #1` |
| HITL #2 | `[2]` | `test-cases.csv`, `data-plan.md` | orchestrator theo ủy quyền (vai QA lead, chủ dữ liệu) | `Chốt HITL #2` |
| HITL #3 | `[4]` | `triage.md` | orchestrator theo ủy quyền | "Quyết định HITL #3" |

- Mọi quyết định ủy quyền ghi ở bảng "Cổng ủy quyền" của `q-and-a.md`; project-manager và qa-reviewer xác nhận sau đợt; chủ đồ án điền ngày xác nhận.

## 11. Rủi ro dự án và cách xử lý

| Rủi ro | Dấu hiệu | Cách xử lý | Chủ rủi ro |
|---|---|---|---|
| Oracle suy từ dữ liệu mẫu | Bất biến chỉ có nguồn là số đếm | Mọi số đếm thành `O-xx` và câu hỏi; review test-design kiểm C-09 | orchestrator |
| Người trả lời câu hỏi cũng là tác giả đề xuất (ủy quyền) | Mọi câu trả lời "Đồng ý đề xuất" | Câu ảnh hưởng lớn nêu riêng để PM, QA, chủ đồ án xác nhận | chủ đồ án |
| Bản chụp vi phạm bất biến nên test đỏ vì dữ liệu | `InvariantViolated` ở lần nháp | Tách đối chứng âm (dữ liệu sửa tạm) và kiểm trên dữ liệu gốc; nhãn `data-issue` | orchestrator |
| CI luôn đỏ vì bug đang mở | Lần nháp trên CI thoát 1 | CI so lần nháp với lần chính thức từng test (`scripts/compare_draft.py`) | orchestrator |
| Rollback lọt, dọn sót | Baseline lệch | Lần chạy không hợp lệ, xử lý nguyên nhân, chạy lần mới (DB-17) | orchestrator |
| Lộ mật khẩu | Máy quét báo | Mật khẩu chỉ ở biến môi trường; Gitleaks trên CI | orchestrator |

## 12. Câu hỏi mở và giả định

- Không còn câu hỏi mở; Q1 → Q23 ở `qa-runs/pagila-rental-payment/q-and-a.md` đã trả lời.
- Giả định: requirement là bản mô phỏng; "bug" là lệch so với ticket đó, không phải lỗi được tác giả Pagila công nhận.

## Ghi chú

- Thời điểm viết: trước lần chạy chính thức (2026-12-23).

## Phụ lục: biên bản họp khởi động (phiên chat tương đương, 2026-12-23)

| Quyết định | Người chốt |
|---|---|
| Feature `pagila-rental-payment` kèm một migration mở rộng / thu hẹp của đồ án; Chinook chỉ ở test mẫu | chủ đồ án (lời yêu cầu; quyết định chủ kit 40) |
| HITL #0 → #3 ủy quyền cho orchestrator, PM + QA xác nhận sau đợt | chủ đồ án |
| CI chạy test thật trên PostgreSQL service ghim digest | chủ đồ án (quyết định chủ kit 42) |
| N = 20 cho test đồng thời | orchestrator theo ủy quyền (Q17) |

## Lịch sử thay đổi

| Ngày | Phiên bản | Thay đổi | Lý do |
|---|---|---|---|
| 2026-12-23 | 1.0 | Tạo kế hoạch | CK-KICKOFF-14 |
