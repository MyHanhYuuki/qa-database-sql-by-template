# Review: executor, pagila-rental-payment

Biên bản review bước `[4]` chạy chính thức và phân loại kết quả của feature pagila-rental-payment.

- **Ngày · Reviewer**: 2026-12-23 · qa-reviewer
- **Phiên bản soát**: `bc2f705`
- **Kết luận**: Đạt. Lần chạy chính thức hợp lệ, hồ sơ đủ trường, số liệu tự đếm lại khớp, mỗi nhãn có bằng chứng. Còn ba điểm Nhỏ về cách ghi, không chặn bước sau.
- **Số phát hiện**: Nghiêm trọng 0, Lớn 0, Nhỏ 3, Nghi ngờ 0
- **Phạm vi · Nguồn đối chiếu**: `run-results/run-20261223T114604Z.json` và `.log`, `triage.md`; đối chiếu `test-cases.csv`, `casebook.md`, `requirement/requirement.md`, `q-and-a.md`, `db/snapshots.json`, `docker-compose.yml`, `rtm.md`

## Phạm vi và cách kiểm

- Máy kiểm: `check_docs.py` 0 lỗi, 0 cảnh báo. Sinh lại RTM bằng `build_rtm.py`: `git diff --stat` rỗng, `rtm.md` không đổi.
- Đọc đủ hồ sơ `.json` (mọi trường ngoài danh sách test, rồi từng test) và toàn bộ `.log` (319 dòng, 8 lỗi).
- Tự đếm: 29 test; 21 passed, 8 failed, 0 skipped, 0 xfailed, 0 error; 25 TC khác nhau; TC-001 có 2 test, TC-021 có 4 test; tập TC của lần chạy bằng đúng tập TC của CSV (25, cả 25 là `automatable`).
- Đối chiếu từng test đỏ với câu trích trong `.log`: số lượt mở, mã `23514`, `23503`, `22003`, số dòng 5, 2 908, 14 665.
- Không chạy lại test: lần chạy chính thức là bằng chứng, và RTM sinh lại từ hồ sơ không báo "Hết hiệu lực", tức `code_hash` của hồ sơ khớp mã hiện tại.

## Checklist

| Mã | Kết quả | Bằng chứng |
|---|---|---|
| CK-DB-03 | Đạt | Hồ sơ có engine `18.7 (Debian 18.7-1.pgdg13+5)`; digest ảnh `sha256:63e9cea0…3d2f` bằng digest ghim ở `docker-compose.yml`; SHA-256 bản chụp `071ee940…` (schema), `a88efa94…` (data) bằng `db/snapshots.json`; Python, psycopg, pytest ghi đủ |
| CK-DB-07 | Đạt | `repeats` có 3 mục, N = 20 mỗi mục, định trước (kế hoạch mục 5.2): TC-007 0/20, TC-008 20/20, TC-009 20/20; khớp `triage.md`, `rtm.md` và dòng assert trong `.log`. Không có lần chạy thêm. Lần 0/20 là ứng viên bug, không gắn `flaky` (C-49) |
| CK-DB-14 | Đạt | `image.ports`: `127.0.0.1:55432`; chỉ một đích |
| CK-DB-18 | Đạt | `baseline_diff` rỗng; `baseline_before` và `baseline_after` bằng nhau ở cả hai bộ dữ liệu (pagila 17 mục gồm `#catalog`, chinook 12 mục); `leftover_disposable` rỗng; `kept` false |
| CK-DB-19 | Đạt | `mode` official; `commit` `fad9a28`, `dirty` false, `uncommitted` rỗng; `code_hash`, digest, SHA-256, baseline, x/N, `exit_code` 1 (khớp `outcome` failed); `valid` true. 29 test khớp 25 TC (TC-001 +1, TC-021 +3), mọi TC có kết quả, giải thích đúng ở `triage.md` mục 2. Mọi lần nháp nằm ngoài `run-results/`, một lần chính thức duy nhất |
| DB-17 | Đạt | Không có lần chạy bị "chạy lại cho đẹp": 4 lần nháp của bước 3 đều được ghi ở `triage.md` mục 1 |

## Kiểm nhãn phân loại

| TC | Nhãn trong triage | Kết quả kiểm | Bằng chứng |
|---|---|---|---|
| TC-005, TC-007 | `real-bug` | Đúng | `.log`: lượt thuê mở thứ hai nhận, 2 lượt mở; 20/20 lần sai. Đối chứng: lượt thứ nhất nhận đúng, TC-008 ở SERIALIZABLE 20/20 nhận `40001`, nên bộ đo phân biệt được đúng và sai |
| TC-013 | `real-bug` | Đúng | Hai giá trị lệch (`2026-08-01`, `now()`), ba giá trị còn lại đúng: biên 2021-12-31 bị từ chối, 2022-01-01 và 2026-07-31 ghi được |
| TC-014 | `real-bug` | Đúng | Một lệch (`-0.01` được lưu); sáu giá trị còn lại đúng, gồm `22003` ở 1000,00 và 999,995 |
| TC-015 | `real-bug` | Đúng | Ba nhánh ở phân vùng 2026-01 lệch (không có `23503`); phân vùng 2022-03 từ chối đúng |
| TC-006, TC-017, TC-018 | `data-issue` | Đúng | Trong hồ sơ `properties.negative_control` của cả ba bất biến có `before 0, broken 1, after 0` (trên dữ liệu đã sửa tạm trong savepoint); trên dữ liệu gốc truy vấn trả 2 908, 5, 14 665 dòng (`InvariantViolated`). Nguyên nhân là dữ liệu, không phải truy vấn |
| 21 test đạt | (không nhãn) | Đúng | Mọi bất biến đạt (INV-02, 05, 06) có bản ghi đối chứng âm đúng dạng 0 / 1 / 0, hash truy vấn khớp `casebook.md` (RTM không báo "Chưa đủ bằng chứng") |

Không có `script-issue`, `env-issue`, `spec-gap` ở lần chính thức: khớp hồ sơ (`reasons` rỗng, 0 error, 0 skipped).

## A. Phát hiện mới

Không có.

## B. Thiếu sót

| # | Vấn đề | Bằng chứng | Mức | Đề xuất |
|---|---|---|---|---|
| E-01 | Số liệu của `triage.md` không nhắc 6 test bị loại khỏi lần chạy | `.log` dòng cuối: `6 deselected`; bộ lọc `--feature` ở `tests/conftest.py` bỏ test không gắn feature (các ví dụ của kit). Người đọc thấy 29 test mà thấy 35 ở dòng cuối `.log` sẽ nghi thiếu test | Nhỏ | Thêm một câu ở mục 2: "6 test của feature khác bị bộ lọc `--feature` loại; không tính vào 29" (DB-20, C-04) |
| E-02 | Dòng "Đối chứng âm: INV-01 → INV-06 đều có bản ghi đỏ (0 / ≥ 1 / 0)" dễ đọc thành "dữ liệu của lần chạy sạch" | Với INV-01, INV-03, INV-04 con số `before 0` là của dữ liệu đã sửa tạm trong savepoint; bước kiểm trên dữ liệu gốc đã đỏ (2 908, 5, 14 665) và là lý do test fail. Bảng nhãn ở dưới đã nói đúng, dòng tóm tắt thì chưa | Nhỏ | Sửa câu: "INV-02, 05, 06: 0 / ≥ 1 / 0 trên dữ liệu gốc; INV-01, 03, 04: 0 / ≥ 1 / 0 trên dữ liệu sửa tạm, dữ liệu gốc đỏ" |

## C. Không nhất quán giữa các file

| # | Vấn đề | Bằng chứng | Mức | Đề xuất |
|---|---|---|---|---|
| E-03 | Quyết định HITL #3 không có dòng ở bảng "Cổng ủy quyền" và không ghi giới hạn của cổng | `q-and-a.md` bảng "Cổng ủy quyền" chỉ có HITL #0, #1, #2; đoạn dưới bảng nói "mỗi cổng thêm một dòng khi quyết định" và chủ đồ án giao cả #3. `triage.md` ghi "Người phân loại: executor-sql (orchestrator)" và HITL #3 do orchestrator quyết, nên người đề xuất severity, người duyệt và người phân loại là một vai; giới hạn này chỉ được ghi cho Q1 → Q23 | Nhỏ | Thêm dòng HITL #3 (người, phạm vi: nhãn, severity, priority, `Deferred` của BUG-01 → BUG-07; ngày ủy quyền; hạn và ngày xác nhận để trống); thêm vào đoạn "Giới hạn đã biết" một câu cho HITL #3. Ngày xác nhận trống tiếp tục chặn điều kiện xong ở bước 8 (CK-FINAL-06) |

## D. Sai kỹ thuật / sai chuẩn

Không có.

## E. Đề xuất quy trình

Không có.

## Việc cần làm trước khi sang bước sau (xếp theo mức độ)

1. Nhỏ: E-01, E-02, E-03 (sửa cùng lượt với bước 6, 7).

Bước sau không bị chặn. Không cần chạy lại lần chính thức.

## Xử lý sau review

| Mã | Xử lý |
|---|---|
| E-01 | Xem mục "Xử lý phát hiện" cuối file |
| E-02 | Xem mục "Xử lý phát hiện" cuối file |
| E-03 | Xem mục "Xử lý phát hiện" cuối file |

## Xử lý phát hiện (lượt sửa của orchestrator, 2026-12-23)

| Mã | Xử lý |
|---|---|
| E-01 | Thêm câu về 6 test của bộ mẫu bị lọc theo `--feature` |
| E-02 | Ghi rõ đối chứng âm của INV-01, INV-03, INV-04 trên dữ liệu sửa tạm, dữ liệu gốc đỏ |
| E-03 | Thêm dòng HITL #3 vào bảng Cổng ủy quyền và câu giới hạn ở `triage.md` |
