# Test Completion Report (Báo cáo hoàn tất kiểm thử)

Báo cáo hoàn tất đợt kiểm thử cơ sở dữ liệu luồng thuê và thanh toán của Pagila trên PostgreSQL cục bộ, feature `pagila-rental-payment`.

- **Đợt**: 2026-12-23 · **Lần chạy chính thức**: `run-20261223T114604Z` (commit `fad9a28`)
- **Người viết**: orchestrator · **Người duyệt**: chủ đồ án (đợt này: theo ủy quyền, PM + QA xác nhận)
- **Khung**: ISO/IEC/IEEE 29119-3 (Test Completion Report), rút gọn; `docs/qa-kit/template-test-completion-report-core.md`
- **Nguồn số liệu**: `qa-runs/pagila-rental-payment/run-results/run-20261223T114604Z.json`, `rtm.md` (sinh bằng `scripts/build_rtm.py`), `triage.md`, `defects.md`

## Tóm tắt và khuyến nghị (Summary and recommendation)

- 25 TC (29 test) chạy một lần chính thức hợp lệ: 21 test đạt, 8 đỏ; baseline sau bằng trước; 6/11 AC đạt.
- Hai function tồn kho, trigger `last_updated`, thuê và trả tiền trong một giao dịch, quyền của vai ứng dụng và migration hạn trả hai pha đều đạt.
- Bốn bug sản phẩm, đều High, so với ticket mô phỏng: CSDL không chặn lượt thuê mở thứ hai trên cùng bản đĩa (0/20 ở hai phiên đồng thời); 49/55 phân vùng thanh toán thiếu khoá ngoại; không có phân vùng cho thanh toán từ 2026-08-01, nên thanh toán ở ngày hiện tại bị từ chối; số tiền âm được ghi.
- Ba bug chất lượng dữ liệu của bản chụp: 2 908 cặp lượt thuê chồng thời gian (Medium), 5 thanh toán sai khách (High), 14 665 thanh toán sớm hơn ngày thuê (Medium).
- **Khuyến nghị**: luồng chưa dùng được cho tiền thật khi chưa có ba ràng buộc (BUG-01, BUG-02, BUG-04) và việc tạo phân vùng định kỳ (BUG-03). Với mục đích học của đồ án: đóng đợt, bug giữ `Deferred`.

## Bảng tương đương môi trường

| Mục | Giá trị |
|---|---|
| Engine | PostgreSQL 18.7 (Debian 18.7-1.pgdg13+5) kèm pgvector 1.0.0 |
| Ảnh | `pgvector/pgvector@sha256:63e9cea029fb69c2afb405eadc3e39e40d0619028d7745d203c04fd3352d3f2d` |
| Bản chụp | DS-01 Pagila commit `6ea53f812254c91a602f61c0ef62beca3fa676b1`; SHA-256 `071ee940…1536` (schema), `a88efa94…02f7` (data); 16 bảng gốc, 122 209 dòng |
| Vai | `qa_test` (không superuser) cho test; `postgres` cho nạp, migration |
| Công cụ | Python 3.12.10, pytest 9.2.0, psycopg 3.3.10 |
| Nơi chạy | Máy cục bộ (Windows, Docker Desktop), cổng `127.0.0.1:55432`; CI: Ubuntu, PostgreSQL service cùng digest |
| Ngày chạy | 2026-12-23 (kết quả của TC-013 ca `now()` phụ thuộc ngày chạy) |

## 1. Phạm vi (Scope)

- Trong: `rental`, `inventory`, `payment` (55 phân vùng), `film_in_stock`, `inventory_held_by_customer`, trigger `last_updated`, migration `001` (mở rộng), `002` (thu hẹp) thêm `rental.due_date`.
- Ngoài: tối ưu truy vấn, sao lưu, phần vector, `get_customer_balance`, `rewards_report`, trạng thái khách, phí trễ hạn, Chinook (`intake.md` mục 5).
- Requirement là ticket mô phỏng; quy tắc đặt sau khám phá dữ liệu, kỳ vọng từ câu trả lời của vai PM (`docs/ke-hoach-kiem-thu.md` mục 2.1).

### Bảng phủ: đối tượng × loại kiểm

| Đối tượng | Ràng buộc | Logic trong CSDL | Đối soát | Giao dịch | Đồng thời | Migration | Quyền |
|---|---|---|---|---|---|---|---|
| `rental` | TC-005 đỏ (BUG-01) | – | TC-006 đỏ (BUG-05) | TC-020 đạt | TC-007 đỏ 0/20 (BUG-01); TC-008, TC-009 đạt 20/20 | TC-022 → TC-025 đạt | TC-021 đạt |
| `payment` | TC-013 đỏ (BUG-03), TC-014 đỏ (BUG-04), TC-015 đỏ (BUG-02) | TC-012 đạt | TC-016 đạt, TC-017 đỏ (BUG-06), TC-018 đỏ (BUG-07), TC-019 đạt | TC-020 đạt | Ngoài phạm vi | – | TC-021 đạt |
| `film_in_stock` | – | TC-001, TC-002 đạt | – | – | – | – | – |
| `inventory_held_by_customer` | – | TC-003, TC-004 đạt | – | – | – | – | – |
| trigger `last_updated` | – | TC-010, TC-011 đạt | – | – | – | TC-022 (luật `last_update`) đạt | – |
| migration 001, 002 | TC-023 đạt | TC-023 đạt | TC-024 đạt (INV-06) | – | TC-025 đạt | TC-022 đạt | – |

Lý do của ô "–": `spec-review.md` mục 4.

## 2. Môi trường (Environment)

- Mỗi lần chạy sao template thành một CSDL dùng một lần, đếm baseline (số dòng, băm nội dung mỗi bảng, dấu vân tay danh mục) trước và sau; test đồng thời và migration dùng CSDL dùng một lần riêng.
- Lần chính thức: commit sạch, container đúng digest, bản chụp đúng SHA-256 (script kiểm trước khi kết nối).

## 3. Kết quả (Results)

| AC | TC | Kết quả |
|---|---|---|
| AC-1 `film_in_stock` | TC-001, TC-002 | Đạt |
| AC-2 `inventory_held_by_customer` | TC-003, TC-004 | Đạt |
| AC-3 một bản đĩa một khách | TC-005 → TC-009 | Không đạt (BUG-01, BUG-05) |
| AC-4 `last_updated` | TC-010, TC-011 | Đạt |
| AC-5 ngày thanh toán, phân vùng | TC-012, TC-013 | Không đạt (BUG-03) |
| AC-6 số tiền | TC-014, TC-019 | Không đạt (BUG-04) |
| AC-7 tham chiếu | TC-015, TC-016 | Không đạt (BUG-02) |
| AC-8 khách, ngày của thanh toán | TC-017, TC-018 | Không đạt (BUG-06, BUG-07) |
| AC-9 thuê và trả tiền một giao dịch | TC-020 | Đạt |
| AC-10 quyền vai ứng dụng | TC-021 | Đạt |
| AC-11 migration hạn trả | TC-022 → TC-025 | Đạt |

| Bất biến | Kết quả trên bản chụp | Đối chứng âm |
|---|---|---|
| INV-01 lượt thuê không chồng | 2 908 cặp vi phạm | Đỏ (dữ liệu sửa tạm) |
| INV-02 thanh toán không mồ côi | 0 | Đỏ, ba nhánh |
| INV-03 thanh toán đúng khách | 5 vi phạm | Đỏ (dữ liệu sửa tạm) |
| INV-04 thanh toán không sớm hơn ngày thuê | 14 665 vi phạm | Đỏ (dữ liệu sửa tạm) |
| INV-05 số tiền không âm | 0 | Đỏ |
| INV-06 hạn trả đúng công thức sau migration | 0 | Đỏ |

- Đồng thời (N = 20): READ COMMITTED kiểm rồi thuê 0/20 đúng một lượt mở; SERIALIZABLE 20/20 phiên sau nhận `40001`; hai phiên trả cùng lượt 20/20 đúng một phiên ghi.
- TC-009, TC-020 kiểm cách dùng engine mà luồng dựa vào (không có function thuê, trả trong Pagila): chỉ đỏ khi engine đổi hành vi; không tính là bằng chứng về đối tượng của Pagila.

## 4. Bug theo severity và priority (Defects by severity and priority)

| Severity | P1 | P2 | P3 | Tổng |
|---|---|---|---|---|
| High | BUG-01, BUG-02, BUG-03 | BUG-04 | BUG-06 | 5 |
| Medium | | BUG-05 | BUG-07 | 2 |

- Lý do từng severity và priority: `defects.md`. RTM sinh bằng script không có cột bug; liên kết bug → AC → TC ở `defects.md`.

- Mọi bug `Deferred` (quyết định HITL #3, `triage.md` mục 3); mỗi bug có `repro.sql` viết tay chạy 2/2 lần trên CSDL mới.
- Bug là lệch so với ticket mô phỏng; đồ án không báo ngược về dự án Pagila.

## 5. Độ phủ (Coverage)

- 11/11 AC có TC; 25/25 TC tự động hoá có kết quả từ lần chính thức; 6/6 bất biến có đối chứng âm đỏ.
- 30 viewpoint: 27 trong phạm vi đều có TC, 3 ngoài phạm vi có lý do (`viewpoint.csv`).

## 6. Sai lệch và rủi ro (Deviations and risks)

- **Ủy quyền cổng**: HITL #0 → #3 do orchestrator quyết theo ủy quyền; người trả lời câu hỏi, người duyệt test phá huỷ và tác giả đề xuất là cùng một vai. Sáu câu ảnh hưởng nhiều nhất (Q1, Q8, Q11, Q12, Q19, Q22) chờ chủ đồ án xác nhận; đổi câu nào thì AC, TC liên quan sửa theo HITL thu nhỏ và chạy lần chính thức mới. Review PM (PM-01) đề nghị xác nhận trước lần chạy chính thức; đồ án đi theo lời giao việc (xác nhận sau đợt) và ghi lệch này.
- **Bước 0 trước `intake.md`**: môi trường được dựng trước khi viết phiếu tiếp nhận vì đích đã có trong lời giao việc (`docs/ai-log.md` #1).
- **Migration do cùng orchestrator viết** cùng AC-11 và INV-06, không có vai phát triển độc lập; giảm bằng đối chứng âm và truy vấn kỳ vọng viết theo câu chữ của AC.
- **Oracle yếu ở biên lấy từ schema**: AC-5 (ngày mở), AC-6 (999,99), biên phân vùng của TC-013 (kế hoạch mục 2.1).
- **Lần nháp và kết quả**: 4 lần nháp của feature trước lần chính thức, 1 lần sau để kiểm `compare_draft.py` (1 lỗi script ở TC-023, sửa trong giới hạn 2 vòng); 1 lần chính thức, không chạy lại.
- **Không có lượt soát độc lập thứ hai** cho bước 1, 2; bước 3 có hai lượt.

## 7. Bài học (Lessons learned)

- Bản chụp vi phạm bất biến làm `neg` dừng ở bước 1: tách thành đối chứng âm trên dữ liệu sửa tạm trong savepoint, rồi kiểm dữ liệu gốc.
- CI chạy nháp mọi feature sẽ luôn đỏ khi có bug đang mở: so lần nháp với lần chính thức từng test (`scripts/compare_draft.py`) thay vì nới test.
- Script đổi `code_hash` phải xong trước lần chính thức, nếu không mọi kết quả thành "Hết hiệu lực".
- Câu phá của đối chứng âm dựa vào chính ràng buộc đang thiếu (INV-02, INV-05) phải đổi khi bug được sửa.

## 8. Khuyến nghị (Recommendation)

- Đóng đợt với 4 bug sản phẩm High và 3 bug chất lượng dữ liệu, đều `Deferred`.
- Nếu luồng dùng cho tiền thật: thêm chỉ mục duy nhất một phần cho lượt mở, khoá ngoại và `CHECK` trên bảng cha `payment`, việc tạo phân vùng định kỳ; xử lý dữ liệu đã hỏng (BUG-05 → BUG-07) là quyết định riêng của chủ dữ liệu.

## 9. Cải tiến trong tương lai (Future improvements)

| Việc | Lý do |
|---|---|
| Ràng buộc loại trừ trên khoảng thời gian thuê (chồng của lượt đã trả) | Q22 để ngoài phạm vi |
| Test lại sau bản sửa của BUG-01 → BUG-04, đổi câu phá của INV-02, INV-05 | Câu phá hiện dựa vào ràng buộc thiếu |
| Trạng thái khách (`active` / `activebool`), phí trễ hạn, `get_customer_balance` | Ngoài phạm vi đợt này (Q4, Q20) |
| Chạy CI ở SERIALIZABLE cho toàn bộ luồng thuê | TC-008 cho thấy mức này chặn được trùng lượt mở |
| `EXPLAIN` cho truy vấn đối soát trên dữ liệu lớn hơn | INV-02 dạng cũ mất 33 s |
| Vai phát triển độc lập viết migration | Giới hạn ở mục 6 |

## Cần người duyệt quyết

| Việc | Hạn |
|---|---|
| Xác nhận sáu câu Q1, Q8, Q11, Q12, Q19, Q22 và các dòng của bảng "Cổng ủy quyền" | 2026-12-30 |
| Có sửa dữ liệu của bản chụp (BUG-05 → BUG-07) cho đợt sau không | Đợt sau |

## Phụ lục cho đội AI agent

- Bảng chạy tiếp: `docs/qa-kit/pipeline-database-sql.md` mục 8.2; số trống tiếp theo ở `CLAUDE.md`.
- Thêm code sau lần chính thức làm đổi `code_hash`: chạy lần chính thức mới trước khi sinh lại RTM.

## Notes (Ghi chú)

- Mọi số liệu lấy từ file kết quả đã commit; `rtm.md` sinh lại bằng script, CI so với bản commit.

## Change history (Lịch sử thay đổi)

| Ngày | Thay đổi |
|---|---|
| 2026-12-23 | Tạo báo cáo |
