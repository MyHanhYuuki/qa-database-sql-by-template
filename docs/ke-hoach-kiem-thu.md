# Kế hoạch kiểm thử và họp khởi động (Test kickoff)

Kế hoạch kiểm thử cơ sở dữ liệu của luồng thuê và thanh toán trên bộ dữ liệu mẫu Pagila nạp vào PostgreSQL cục bộ, bằng SQL, pytest và psycopg, theo qa-agent-kit topic `database-sql`.

- **Phiên bản**: 1.1 · 2026-12-23
- **Người duyệt**: chủ đồ án · **Trạng thái**: bản 1.0 viết cùng bước 1, 2; bản 1.1 sau review PM (`reviews/pm/20261223-kickoff.md`), duyệt ngày 2026-12-23 theo ủy quyền (Q21, bảng Cổng ủy quyền của `qa-runs/pagila-rental-payment/q-and-a.md`); PM + QA xác nhận 2026-12-23 theo giao việc của chủ đồ án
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

### 2.1 Nguồn gốc quy tắc

- Quy tắc của ticket viết **sau** lần khám phá dữ liệu (O-01 → O-13): khám phá cho biết nên hỏi gì; câu trả lời của vai PM đặt quy tắc, không lấy số đếm làm kỳ vọng.
- Hai quy tắc có biên lấy từ chính schema, nên là oracle yếu hơn: AC-5 (ngày mở 2022-01-01 trùng phân vùng đầu), AC-6 (999,99 là giới hạn của `numeric(5,2)`); Q23 dùng biên phân vùng 2026-07 / 2026-08 làm giá trị đầu vào. Kỳ vọng ở các biên đó vẫn từ câu trả lời của vai PM.
- Mọi bug của đồ án là "lệch so với ticket mô phỏng", không phải lỗi được tác giả Pagila công nhận; đồ án không báo ngược về dự án gốc.
- Migration được test (001, 002) và bất biến INV-06 cùng do orchestrator viết: không có vai phát triển độc lập. Giảm rủi ro bằng đối chứng âm của INV-06 và truy vấn kỳ vọng viết theo câu chữ của AC-11, không theo SQL của migration; giới hạn này ghi ở báo cáo hoàn tất.

## 3. Phân tích rủi ro và chiến lược theo tính năng

Thang: khả năng và ảnh hưởng Thấp / Trung bình / Cao; mức = ô cao hơn của hai, Cao khi cả hai từ Trung bình trở lên và một là Cao.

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

| Priority | Nghĩa |
|---|---|
| P1 | Sửa trước khi dùng luồng cho tiền thật |
| P2 | Sửa trong đợt tới |
| P3 | Khi có thời gian |

- Priority do chủ đồ án đặt (đợt này: orchestrator theo ủy quyền), tách khỏi severity.
- **Bug đã biết, giữ test đỏ**: dữ liệu mẫu không có đội sửa, bug giữ `Deferred` có quyết định ở HITL #3 (pipeline mục 9); test của bug không bị đánh dấu `xfail` hay bỏ, vẫn đỏ ở mọi lần chạy.
- **Tái hiện độc lập**: mỗi bug có `repro.sql` viết tay, khác code test, chạy ≥ 2 lần trên CSDL mới sao từ template (DB-21).
- Vi phạm của bản chụp là `data-issue`, ghi thành bug chất lượng dữ liệu, không sửa bản chụp.

### 5.2 Cỡ mẫu và số lần lặp

- Test đồng thời: N = 20 mỗi kịch bản, định trước, báo x/N (DB-06).
- Một lần chạy chính thức hợp lệ cho mỗi `code_hash`; không chạy lại để lấy lần đẹp (executor-sql). Lần chạy không hợp lệ (`run-error`, `invalid-*`) không chấm test nào: xử lý nguyên nhân rồi chạy lần mới; mọi lần đều giữ trong `run-results/` và `triage.md`.

### 5.3 CI

- CI dựng PostgreSQL service ghim digest, nạp bản chụp, chạy test đơn vị, máy kiểm, lần nháp của mọi feature và sinh lại RTM (quyết định chủ kit 42).
- "CI xanh" nghĩa là: lần nháp trên CI tái hiện lần chính thức hợp lệ mới nhất từng test (cùng kết cục, cùng chỗ hỏng, còn đủ đối chứng âm; `scripts/compare_draft.py`), RTM sinh lại khớp bản commit, Gitleaks sạch. CI không xanh vì test được nới. Giới hạn: chỗ hỏng so ở mức `file:dòng: ngoại lệ`; hai lỗi khác nhau trong cùng một câu `assert` không phân biệt được (review S-08).
- Thứ tự commit: test và script CI commit trước, lần chạy chính thức chạy trên commit đó, kết quả commit tiếp; hai commit đẩy cùng lúc, nên lần CI đầu đã có `run-results/`. Lần CI đầu là một bước kiểm chứng: đỏ thì sửa nguyên nhân, không nới kiểm.

## 6. Môi trường và dữ liệu test

- PostgreSQL 18.7 + pgvector, ảnh ghim digest, cổng `127.0.0.1:55432`; Python 3.12, pytest 9.2.0, psycopg 3.3.10 (khoá hash).
- Dữ liệu: DS-01 tải theo URL ghim, kiểm SHA-256; không commit.
- Ngân sách: nạp khoảng 15 s; một lần chạy (nháp hay chính thức) khoảng 1 phút; tối đa 2 lần nháp mỗi TC ở bước 3.

### 6.1 Giới hạn tác động lên hệ thống được test

- Chỉ đích ở `qa-targets.json`; lệnh ghi, migration chỉ trên bản sao dùng một lần; không host công khai nào nhận tải.

## 7. Tiêu chí bắt đầu, kết thúc, tạm dừng

- **Bắt đầu lần chạy chính thức**: ba nhãn cổng đã điền; `check_sql.py`, `check_docs.py` 0 lỗi; test đơn vị đạt với CSDL; mọi đối chứng âm đã đỏ ở lần nháp; baseline nháp khớp; `reviews/review-script-gen.md` không còn Nghiêm trọng / Lớn; file quyết định lần chạy đã commit; container chạy đúng digest, bản chụp khớp SHA-256 (script kiểm lúc chạy).
- **Kết thúc** (nhóm 1 của `docs/qa-kit/pipeline-database-sql.md` mục 11): tài liệu của mọi bước và review có mặt, máy kiểm 0 lỗi; mọi `INV-nn` có truy vấn, kỳ vọng và đối chứng âm đã đỏ; lần chính thức hợp lệ, baseline sau bằng trước, số test khớp số TC; thao tác bị từ chối có bước đọc lại; x/N với N đã duyệt; quét riêng tư sạch; cổng ủy quyền có ngày xác nhận hay nêu ở "Cần người duyệt quyết". Bug `Deferred` không chặn việc đóng đợt nhưng cần quyết định HITL #3 có ngày. Nhóm 2 (sẵn sàng phát hành): không áp dụng, dữ liệu mẫu không phát hành.
- **Tạm dừng**: baseline lệch, `env-issue`, template bẩn; tải bản chụp lỗi hay SHA-256 khác; không kéo được ảnh theo digest; cổng 55432 bị chiếm; phiên làm việc đứt hay hết hạn mức của công cụ AI.
- **Chạy lại sau tạm dừng**: nguyên nhân đã ghi ở `triage.md`; `load_snapshot.py` nạp lại khớp bản ghim; lần nháp hợp lệ; rồi lần chính thức mới (lần cũ vẫn giữ).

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

- Vai "A" của chủ đồ án ở các dòng trên đợt này do orchestrator giữ theo ủy quyền (mục 10).

## 10. Giao tiếp và điểm duyệt (HITL)

| Điểm duyệt | Sau bước | Đầu vào | Người quyết | Đầu ra |
|---|---|---|---|---|
| HITL #0 | `[0a]` | `intake.md` | orchestrator theo ủy quyền | `Chốt HITL #0` |
| HITL #1 | `[1]` | requirement, `casebook.md` bất biến, kế hoạch này | orchestrator theo ủy quyền (vai PM) | `Chốt HITL #1` |
| HITL #2 | `[2]` | `test-cases.csv`, `data-plan.md` | orchestrator theo ủy quyền (vai QA lead, chủ dữ liệu) | `Chốt HITL #2` |
| HITL #3 | `[4]` | `triage.md` | orchestrator theo ủy quyền | "Quyết định HITL #3" |

- Mọi quyết định ủy quyền ghi ở bảng "Cổng ủy quyền" của `q-and-a.md`; project-manager và qa-reviewer xác nhận sau đợt. Chủ đồ án giao hai vai này điền ngày xác nhận thay mình: bốn cổng xác nhận 2026-12-23, mục "Căn cứ xác nhận" của `q-and-a.md`.
- **Giới hạn ủy quyền**: orchestrator không tự quyết: chấp nhận rủi ro thay chủ đồ án ngoài quyết định `Deferred` của dữ liệu mẫu; sửa bản chụp; đổi AC sau HITL #1 mà không qua HITL thu nhỏ; công bố ra ngoài repo. Push lên repo của đồ án: lời giao việc của chủ đồ án cho phép commit và push ở mỗi mốc (C-35 được đáp ứng bằng lời cho phép đó, ghi ở đây).
- Lần chạy chính thức chạy theo ủy quyền trước khi chủ đồ án xác nhận (review PM-01 đề nghị xác nhận trước): lời giao việc ủy quyền cả HITL #0 → #3 và cho xác nhận sau đợt; nếu chủ đồ án đổi câu trả lời, lần chính thức mới chạy theo rủi ro ở mục 11.

## 11. Rủi ro dự án và cách xử lý

| Rủi ro | Dấu hiệu | Cách xử lý | Chủ rủi ro |
|---|---|---|---|
| Oracle suy từ dữ liệu mẫu | Bất biến chỉ có nguồn là số đếm | Mọi số đếm thành `O-xx` và câu hỏi; review test-design kiểm C-09 | orchestrator |
| Câu trả lời đã ủy quyền bị đổi khi xác nhận, hay quá hạn 2026-12-30 chưa xác nhận | Câu Q1, Q8, Q11, Q12, Q19, Q22 bị sửa; cột ngày xác nhận còn trống sau hạn | Sửa AC, TC theo HITL #2 thu nhỏ, chạy lần chính thức mới; quá hạn thì nêu ở "Cần người duyệt quyết" | chủ đồ án |
| Bản chụp hay ảnh không tải được nữa | Tải lỗi, digest không kéo được | Tạm dừng; ghim bản mới qua HITL #0 bổ sung | orchestrator |
| CI khác lần chạy ở máy | `compare_draft.py` báo khác | Tìm nguyên nhân (hệ điều hành, thời gian), không nới so sánh | orchestrator |
| Kết quả đồng thời khác theo môi trường | x/N khác giữa máy và CI | Thứ tự thao tác cố định trong test; ghi x/N cả hai nơi | orchestrator |
| Severity bị thổi phồng, testware hỏng bị tính là bug | Bug không tái hiện bằng `repro.sql` viết tay | Tái hiện độc lập ≥ 2 lần trước khi ghi bug (DB-21); review bước 6 | orchestrator |
| Hết hạn mức của công cụ AI giữa đợt | Phiên đứt | Trạng thái ở log tiến độ và `ai-log.md`; chạy tiếp theo bảng chạy tiếp của pipeline | orchestrator |
| Bản chụp vi phạm bất biến nên test đỏ vì dữ liệu | `InvariantViolated` ở lần nháp | Tách đối chứng âm (dữ liệu sửa tạm) và kiểm trên dữ liệu gốc; nhãn `data-issue` | orchestrator |
| CI luôn đỏ vì bug đang mở | Lần nháp trên CI thoát 1 | CI so lần nháp với lần chính thức từng test (`scripts/compare_draft.py`) | orchestrator |
| Rollback lọt, dọn sót | Baseline lệch | Lần chạy không hợp lệ, xử lý nguyên nhân, chạy lần mới (DB-17) | orchestrator |
| Lộ mật khẩu | Máy quét báo | Mật khẩu chỉ ở biến môi trường; Gitleaks trên CI | orchestrator |

### 11.1 Kết cục sau đợt

| Rủi ro | Kết cục |
|---|---|
| Oracle suy từ dữ liệu mẫu | Không xảy ra: review test-design kiểm C-09; biên lấy từ schema ghi ở 2.1 |
| Người trả lời câu hỏi là tác giả đề xuất | Đã xảy ra: sáu câu xác nhận sau đợt (2026-12-23, chủ đồ án giao PM, QA xác nhận), không câu nào đổi |
| Bản chụp vi phạm bất biến | Đã xảy ra: 3 bất biến; xử lý bằng đối chứng âm trên dữ liệu sửa tạm |
| CI luôn đỏ vì bug đang mở | Không xảy ra: CI xanh lần đầu nhờ `compare_draft.py` |
| Rollback lọt, dọn sót | Không xảy ra: baseline = ở mọi lần chạy |
| Lộ mật khẩu | Không xảy ra: Gitleaks sạch |
| Các rủi ro còn lại | Không xảy ra |

## 12. Câu hỏi mở và giả định

| Câu | Trạng thái | Chờ |
|---|---|---|
| Q1, Q8, Q11, Q12, Q19, Q22 | Đã trả lời theo ủy quyền; xác nhận 2026-12-23 (chủ đồ án giao PM, QA xác nhận) | Không |
| Q2 → Q7, Q9, Q10, Q13 → Q18, Q20, Q21, Q23 | Đã trả lời theo ủy quyền; xác nhận chung cùng bốn cổng 2026-12-23 | Không |
- Giả định: requirement là bản mô phỏng; "bug" là lệch so với ticket đó, không phải lỗi được tác giả Pagila công nhận.

## Ghi chú

- Thời điểm viết: bản 1.0 cùng bước 1, 2 (khi test case đã có); bản 1.1 sau review PM, trước lần chạy chính thức.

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
| 2026-12-23 | 1.1 | Nguồn gốc quy tắc (2.1), thang rủi ro, priority, bug đã biết, tái hiện độc lập, CI (5.3), ngân sách, tiêu chí bắt đầu / kết thúc / tạm dừng / chạy lại, thêm 6 rủi ro, câu chờ xác nhận | Review PM PM-03 → PM-12 |
| 2026-12-23 | 1.1 | Trạng thái xác nhận ở đầu file, mục 10, 11, 11.1, 12: cổng ủy quyền và sáu câu đã xác nhận; không đổi phạm vi, tiêu chí | Chủ đồ án giao project-manager, qa-reviewer xác nhận |
