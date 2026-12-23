# Test Completion Report (Báo cáo hoàn tất kiểm thử)

Báo cáo hoàn tất đợt kiểm thử cơ sở dữ liệu luồng thuê và thanh toán của Pagila trên PostgreSQL cục bộ, feature `pagila-rental-payment`.

- **Đợt**: 2026-12-23 · **Lần chạy chính thức**: `run-20261223T114604Z` (commit `fad9a28`)
- **Người viết**: orchestrator · **Người soát**: qa-reviewer (`reviews/review-completion-20261223.md`), project-manager (`reviews/pm/20261223-closing.md`) · **Người duyệt**: project-manager và qa-reviewer theo giao việc của chủ đồ án, duyệt 2026-12-23
- **Khung**: `docs/qa-kit/template-test-completion-report-core.md` (theo ISTQB CTFL v4.0.1 mục 5.3.2), rút gọn
- **Nguồn số liệu**: `qa-runs/pagila-rental-payment/run-results/run-20261223T114604Z.json`, `rtm.md` (sinh bằng `scripts/build_rtm.py`), `triage.md`, `defects.md`

## Tóm tắt và khuyến nghị (Summary and recommendation)

- **Trạng thái đóng đợt**: tiêu chí kết thúc nhóm 1 đạt 6/6; bốn dòng "Cổng ủy quyền" có ngày xác nhận 2026-12-23 (chủ đồ án giao project-manager, qa-reviewer xác nhận). Đợt đóng.
- **Căn cứ của kết luận**: 4 bug sản phẩm dựa trên câu trả lời Q1, Q8, Q11, Q12 của vai PM theo ủy quyền; sáu câu then chốt (Q1, Q8, Q11, Q12, Q19, Q22) được project-manager, qa-reviewer xác nhận sau đợt theo giao việc của chủ đồ án, không câu nào đổi (`q-and-a.md` mục "Căn cứ xác nhận"). Các câu vẫn là giả định của ticket mô phỏng, không phải hành vi tác giả Pagila công bố.
- 25 TC (29 test) chạy một lần chính thức hợp lệ: 21 test đạt, 8 đỏ; baseline sau bằng trước; 6/11 AC đạt.
- Hai function tồn kho, trigger `last_updated`, quyền của vai ứng dụng và migration hạn trả hai pha đều đạt. AC-9 (thuê và trả tiền một giao dịch) đạt, nhưng TC-020 chỉ kiểm hành vi giao dịch của engine, Pagila không có function thuê.
- Bốn bug sản phẩm, đều High, so với ticket mô phỏng: CSDL không chặn lượt thuê mở thứ hai trên cùng bản đĩa (0/20 ở hai phiên đồng thời); 49/55 phân vùng thanh toán thiếu khoá ngoại; không có phân vùng cho thanh toán từ 2026-08-01, nên thanh toán ở ngày hiện tại bị từ chối; số tiền âm được ghi.
- Ba bug chất lượng dữ liệu của bản chụp: 2 908 cặp lượt thuê chồng thời gian (Medium), 5 thanh toán sai khách (Critical theo kế hoạch 5.1: tiền đã ghi sai), 14 665 thanh toán sớm hơn ngày thuê (Medium).
- **Khuyến nghị**: nếu luồng này là luồng thật, nó chưa đủ cho tiền thật khi chưa có ba ràng buộc (BUG-01, BUG-02, BUG-04) và việc tạo phân vùng định kỳ (BUG-03). Với mục đích học của đồ án: đóng đợt, bug giữ `Deferred`.

### Tiêu chí kết thúc

| Tiêu chí (nhóm 1, pipeline mục 11) | Mục tiêu | Thực tế | Đạt |
|---|---|---|---|
| Tài liệu của mọi bước, review, máy kiểm | Đủ; `check_docs`, `check_sql` 0 lỗi | Đủ; 0 lỗi | Đạt |
| Bất biến có truy vấn, kỳ vọng, đối chứng âm đỏ | 6/6 | 6/6 | Đạt |
| Test cô lập, engine đích, hồ sơ lần chạy | Có | Có (digest, SHA-256, commit, `code_hash`) | Đạt |
| Thao tác bị từ chối có bước đọc lại | Mọi TC có thao tác bị từ chối | Có | Đạt |
| Lần chính thức hợp lệ, baseline, số test khớp TC, RTM | Có | Hợp lệ, baseline =, 29 test / 25 TC, RTM sinh bằng script | Đạt |
| x/N với N đã duyệt; quét riêng tư; cổng ủy quyền có ngày xác nhận | Có | x/N và quét đạt; 4/4 cổng có ngày xác nhận 2026-12-23 | Đạt |
| Nhóm 2 (sẵn sàng phát hành) | – | Không áp dụng: dữ liệu mẫu không phát hành | – |

### Bảng kết quả

| Số đo | Giá trị |
|---|---|
| TC đạt / đỏ | 17 / 8 (trên 25) |
| Test đạt / đỏ | 21 / 8 (trên 29) |
| Kết quả bất ngờ (đỏ ngoài ứng viên đã nêu ở lần nháp) | 0 |
| Test chập chờn | 0 (không có nhãn `flaky`; x/N giống nhau ở 5 lần nháp, lần chính thức và CI) |
| AC có TC / AC đạt | 11/11 / 6/11 |
| Thời gian lần chính thức | 39 s |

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

- Bản công khai để tham khảo: https://github.com/devrimgunduz/pagila (PostgreSQL License); chi tiết ở `docs/he-thong-duoc-test.md`.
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
| Critical | | | BUG-06 | 1 |
| High | BUG-01, BUG-02, BUG-03, BUG-04 | | | 4 |
| Medium | | BUG-05 | BUG-07 | 2 |
| Low | | | | 0 |

- Lý do từng severity và priority: `defects.md`. RTM sinh bằng script không có cột bug; liên kết bug → AC → TC ở `defects.md`.

- Mọi bug `Deferred` (quyết định HITL #3, `triage.md` mục 3); mỗi bug có `repro.sql` viết tay chạy 2/2 lần trên CSDL mới.
- Bug là lệch so với ticket mô phỏng; đồ án không báo ngược về dự án Pagila.

## 5. Độ phủ (Coverage)

- 11/11 AC có TC; 25/25 TC tự động hoá có kết quả từ lần chính thức; 6/6 bất biến có đối chứng âm đỏ.
- 30 viewpoint: 27 trong phạm vi đều có TC, 3 ngoài phạm vi có lý do (`viewpoint.csv`).

## 6. Sai lệch và rủi ro (Deviations and risks)

- **Ủy quyền cổng**: HITL #0 → #3 do orchestrator quyết theo ủy quyền; người trả lời câu hỏi, người duyệt test phá huỷ và tác giả đề xuất là cùng một vai. Sáu câu ảnh hưởng nhiều nhất (Q1, Q8, Q11, Q12, Q19, Q22) được xác nhận sau đợt (2026-12-23, chủ đồ án giao project-manager, qa-reviewer), không câu nào đổi, nên AC, TC và lần chính thức giữ nguyên. Review PM (PM-01) đề nghị xác nhận trước lần chạy chính thức; đồ án đi theo lời giao việc (xác nhận sau đợt) và ghi lệch này. Người xác nhận vẫn là các vai agent, không phải người ngoài dự án.
- **Bước 0 trước `intake.md`**: môi trường được dựng trước khi viết phiếu tiếp nhận vì đích đã có trong lời giao việc (`docs/ai-log.md` #1).
- **Migration do cùng orchestrator viết** cùng AC-11 và INV-06, không có vai phát triển độc lập; giảm bằng đối chứng âm và truy vấn kỳ vọng viết theo câu chữ của AC.
- **Oracle yếu ở biên lấy từ schema**: AC-5 (ngày mở), AC-6 (999,99), biên phân vùng của TC-013 (kế hoạch mục 2.1).
- **Lần nháp và kết quả**: 4 lần nháp của feature trước lần chính thức và 1 lần sau (kiểm `compare_draft.py`, `triage.md` mục 1); lỗi script của TC-023 ở lần nháp thứ 2, sửa ở lần thứ 3 (vòng 1/2 của TC đó). Giới hạn "tối đa 2 lần nháp mỗi TC" hiểu là 2 vòng sửa mỗi TC; cả feature chạy 4 lần nháp vì các lần sau do lượt sửa theo review, không phải chạy lại để lấy lần đẹp. 1 lần chính thức, không chạy lại.
- **Không có lượt soát độc lập thứ hai** cho bước `[0a]`, 1, 2 và 6 (lượt sửa do orchestrator tự kiểm, review cuối kiểm lại các phát hiện chính); bước 3 có hai lượt.
- **Bước 0, ca kiểm âm của bản chụp**: sửa một byte của file đã tải thì `load_snapshot.py` xoá file và tải lại, không dừng như mô tả của pipeline; không nạp dữ liệu sai, nhưng ca kiểm âm như mô tả không đỏ. Ca checksum sai có trong test đơn vị của script (`docs/ai-log.md` #1).
- **Tiêu chí kết thúc**: bản trước ghi đóng đợt khi dòng ngày xác nhận còn trống (cách hiểu nới hơn kit); dòng này đạt từ 2026-12-23, nên không còn lệch.
- **Ngân sách thực tế**: nạp 15 s; 5 lần nháp khoảng 1 phút mỗi lần; lần chính thức 39 s; CI 75 s; mức dùng công cụ AI không đo trong đồ án.

## 7. Bài học (Lessons learned)

Chi tiết từng bài học: `docs/ai-log.md` #2, #5 → #7.

- Bản chụp vi phạm bất biến làm `neg` dừng ở bước 1: tách thành đối chứng âm trên dữ liệu sửa tạm trong savepoint, rồi kiểm dữ liệu gốc.
- CI chạy nháp mọi feature sẽ luôn đỏ khi có bug đang mở: so lần nháp với lần chính thức từng test (`scripts/compare_draft.py`) thay vì nới test.
- Script đổi `code_hash` phải xong trước lần chính thức, nếu không mọi kết quả thành "Hết hiệu lực".
- Câu phá của đối chứng âm dựa vào chính ràng buộc đang thiếu (INV-02, INV-05) phải đổi khi bug được sửa.

## 8. Khuyến nghị (Recommendation)

- Đóng đợt với 4 bug sản phẩm High và 3 bug chất lượng dữ liệu, đều `Deferred` (cổng ủy quyền xác nhận 2026-12-23).
- **Đợt sau**: test lại khi có bản sửa của BUG-01 → BUG-04; ràng buộc loại trừ cho lượt đã trả (Q22).
- Nếu luồng dùng cho tiền thật: thêm chỉ mục duy nhất một phần cho lượt mở, khoá ngoại và `CHECK` trên bảng cha `payment`, việc tạo phân vùng định kỳ; xử lý dữ liệu đã hỏng (BUG-05 → BUG-07) là quyết định riêng của chủ dữ liệu.

## 9. Cải tiến trong tương lai (Future improvements)

Sắp theo rủi ro, cao trước.

| Việc | Lý do | Điều kiện trước khi làm | Ước lượng |
|---|---|---|---|
| Test lại sau bản sửa của BUG-01 → BUG-04, đổi câu phá của INV-02, INV-05 | Câu phá hiện dựa vào ràng buộc thiếu | Có bản sửa (migration của đồ án hay bản Pagila mới) | 1 lần nháp, 1 lần chính thức |
| Ràng buộc loại trừ trên khoảng thời gian thuê (chồng của lượt đã trả) | Q22 để ngoài phạm vi | Xử lý dữ liệu của BUG-05 | 2–3 TC |
| Ghim `TimeZone` UTC trong migration `001` (`SET LOCAL TimeZone = 'UTC'`) | Công thức hạn trả của Q19 "(UTC)" hiện dựa vào `TimeZone` UTC của máy chủ; phiên ở múi giờ có giờ mùa hè cộng ngày khác (PM + QA, 2026-12-23) | Sửa `db/` đổi `code_hash`: cần lần chính thức mới | 1 lần nháp, 1 lần chính thức |
| Vai phát triển độc lập viết migration | Giới hạn ở mục 6 | Có vai thứ hai | – |
| Trạng thái khách (`active` / `activebool`), phí trễ hạn, `get_customer_balance` | Ngoài phạm vi đợt này (Q4, Q20) | Câu hỏi requirement mới | Một feature |
| Luồng thuê chạy ở SERIALIZABLE | TC-008 cho thấy mức này chặn được trùng lượt mở | Quyết định của chủ đồ án | 1–2 TC |
| `EXPLAIN` cho truy vấn đối soát trên dữ liệu lớn hơn | INV-02 dạng cũ mất 33 s | Bản chụp lớn hơn | Nhỏ |

## Cần người duyệt quyết

| Việc | Hạn |
|---|---|
| Xác nhận sáu câu Q1, Q8, Q11, Q12, Q19, Q22 và các dòng của bảng "Cổng ủy quyền" | Đã quyết 2026-12-23 (chủ đồ án giao PM, QA xác nhận): xác nhận cả sáu câu và bốn cổng |
| Có sửa dữ liệu của bản chụp (BUG-05 → BUG-07) cho đợt sau không | Đợt sau |

## Phụ lục cho đội AI agent

- Bảng chạy tiếp: `docs/qa-kit/pipeline-database-sql.md` mục 8.2; số trống tiếp theo ở `CLAUDE.md`.
- Thêm code sau lần chính thức làm đổi `code_hash`: chạy lần chính thức mới trước khi sinh lại RTM.
- Commit gốc của lần chính thức: `fad9a28`; kết quả: `bc2f705`; CI xanh lần đầu trên `bc2f705` (checks run 51325347093, gitleaks run 51325347139).
- Bằng chứng: `qa-runs/pagila-rental-payment/run-results/`, `evidence/bugs/`.
- Dọn khi đóng đợt: `docker --context default compose down -v --remove-orphans` (giữ ảnh); mọi lần chạy đã xoá CSDL dùng một lần của mình (`leftover_disposable` rỗng).

## Notes (Ghi chú)

- Mọi số liệu lấy từ file kết quả đã commit; `rtm.md` sinh lại bằng script, CI so với bản commit.

## Change history (Lịch sử thay đổi)

| Ngày | Thay đổi | Lý do |
|---|---|---|
| 2026-12-23 | Tạo báo cáo | Bước 9 |
| 2026-12-23 | Trạng thái đóng đợt, bảng tiêu chí kết thúc, bảng kết quả, điều kiện của kết luận, BUG-06 Critical, BUG-04 P1, sai lệch đủ hơn, ngân sách, cải tiến theo rủi ro | Review hoàn tất R-01 → R-10, review cuối F-01 → F-09, review PM đóng đợt PM-C-01 → PM-C-08 |
| 2026-12-23 | Người duyệt; nhóm 1 đạt 6/6, đợt đóng; căn cứ của kết luận; mục 6 ủy quyền cổng và tiêu chí kết thúc; mục 8; mục 9 thêm việc ghim `TimeZone` của migration; "Cần người duyệt quyết" ghi đã quyết | Chủ đồ án giao project-manager, qa-reviewer xác nhận cổng ủy quyền và sáu câu |
