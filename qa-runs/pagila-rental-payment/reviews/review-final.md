# Review: final, pagila-rental-payment

Biên bản review cuối (bước `[8]`) của feature pagila-rental-payment, kèm lượt 2 của review defects.

- **Ngày · Reviewer**: 2026-12-23 · qa-reviewer
- **Phiên bản soát**: `d2b43e4`
- **Kết luận**: Cần sửa. Số liệu khớp nguồn, lần chạy hợp lệ, riêng tư sạch. Còn hai điểm Lớn sửa được cục bộ: một dòng điều kiện xong nhóm 1 chưa đạt nhưng tài liệu khuyến nghị đóng đợt; nhật ký AI dừng ở bước 3.
- **Số phát hiện**: Nghiêm trọng 0, Lớn 2, Nhỏ 7, Nghi ngờ 0
- **Phạm vi · Nguồn đối chiếu**: toàn bộ `qa-runs/pagila-rental-payment/`, `README.md`, `docs/ke-hoach-kiem-thu.md`, `docs/ai-log.md`, `CLAUDE.md`; `pipeline-database-sql.md` mục 4, 10, 11; `checklist-database-sql.md`

## Phạm vi và cách kiểm

- Máy kiểm: `check_docs.py` 0 lỗi, 0 cảnh báo; `check_sql.py` 0 lỗi. `build_rtm.py pagila-rental-payment`: 25 TC có kết quả, 0 cảnh báo; `rtm.md` không đổi sau khi sinh lại.
- `git status --short` sau các lệnh: chỉ có `reviews/pm/20261223-closing.md` chưa theo dõi. File này không do lượt soát này tạo và không nằm trong phạm vi soát.
- Tự đếm từ `run-results/run-20261223T114604Z.json`: 29 test, 21 passed, 8 failed, 0 skipped, 0 xfailed, 0 error. `valid` true, `dirty` false, commit `fad9a28`. `baseline_diff` rỗng, `leftover_disposable` rỗng.
- Theo TC: 25 TC, 17 TC đạt, 8 TC đỏ (TC-005, 006, 007, 013, 014, 015, 017, 018). Theo AC: 6/11 đạt (AC-1, 2, 4, 9, 10, 11).
- Đối chứng âm trong hồ sơ: INV-01, 03, 04, 05, 06 mỗi cái một bản ghi 0 / 1 / 0; INV-02 ba bản ghi.
- x/N: TC-007 0/20, TC-008 20/20, TC-009 20/20.
- Baseline Pagila: 16 bảng, tổng 122 209 dòng, khớp `db/snapshots.json` và log nạp của CI.
- `test-cases.csv`: 25 TC, đều `approved`, mỗi TC có `data_layer`. `viewpoint.csv`: 30 viewpoint, 27 trong phạm vi đều có TC, 3 ngoài phạm vi.
- CI trên `bc2f705`: `checks` run 51325347093 thành công. Log có: nạp khớp bản ghim, 173 test đơn vị đạt, nháp `example` 6/6, nháp feature khớp lần chính thức từng test (21 passed, 8 failed), RTM khớp. `gitleaks` run 51325347139 thành công. Commit `d2b43e4` chưa có CI.
- Quét riêng tư trên các file đã theo dõi: không email (trừ địa chỉ giả trong test đơn vị), không đường dẫn máy, không mật khẩu. File dữ liệu tải về không được commit. Bằng chứng bug chỉ có mã số.
- Không kết nối CSDL. Không chạy lại lần nháp.

## Điều kiện xong nhóm 1 (`pipeline-database-sql.md` mục 11)

| Dòng | Kết quả | Bằng chứng |
|---|---|---|
| Đủ tài liệu của mục 4; review của mọi bước; máy kiểm 0 lỗi | Đạt | Đủ file của mục 4. Review có cho `[0a]`, `[1]`, `[2]`, `[3]`, `[4]`, `[6]`/`[7]`; bước 5 không chạy vì lần chính thức không có `script-issue`. Luật lượt 2 thiếu ở bốn bước, đã bù ở lượt này (F-02) |
| Mọi `INV-nn` có truy vấn vi phạm, kỳ vọng độc lập, đối chứng âm đỏ; mọi ràng buộc trong phạm vi có TC | Đạt, một ghi chú | 6/6 bất biến có bản ghi đỏ ở lần chính thức. Ràng buộc sẵn có của `rental` chưa có TC hay lý do loại (F-04) |
| Test cô lập; migration trên engine đích; lần chính thức ghi engine, phiên bản, digest, SHA-256 | Đạt | Hồ sơ lần chạy có `server_version`, `image.pinned`, `repo_digests`, SHA-256 hai file Pagila; migration chạy trên CSDL dùng một lần cùng container |
| Thao tác bị từ chối có bước đọc lại | Đạt | `tests/test_payment.py :: try_pay` đếm `payment` trước và sau mỗi ca; `test_rental_rules.py :: test_rent_and_pay_failing_at_payment_keeps_nothing`, `test_application_role_cannot_truncate_or_alter` so số dòng trước và sau |
| Baseline sau bằng trước; số test khớp số TC; RTM không có TC đạt không có lần chạy hợp lệ | Đạt | `baseline_diff` rỗng; 29 test / 25 TC (TC-001 hai test, TC-021 bốn tham số); RTM chỉ đọc lần chạy hợp lệ |
| x/N với N đã duyệt; dòng sót 0; riêng tư sạch; cổng ủy quyền có ngày xác nhận | **Không đạt** | N = 20 có ở `data-plan.md` (HITL #2); sót 0; riêng tư sạch. Cột "Ngày xác nhận của chủ đồ án" trống ở cả bốn dòng của `q-and-a.md` mục "Cổng ủy quyền" (F-01) |

Nhóm 2 (sẵn sàng phát hành): không áp dụng, dữ liệu mẫu không phát hành. Nếu là sản phẩm thật thì không đạt: 4 bug High đang mở (BUG-01 → BUG-04), chưa có quyết định chấp nhận rủi ro.

## Checklist

| Mã | Kết quả | Bằng chứng |
|---|---|---|
| CK-FINAL-01 | Không đạt | Bảng trên: một dòng nhóm 1 chưa đạt (F-01) |
| CK-FINAL-02 | Đạt | 25 TC, 8 TC đỏ, 7 bug, 11 AC khớp giữa `test-cases.csv`, `triage.md`, `defects.md`, `rtm.md` và hồ sơ lần chạy; severity và priority ở `defects.md` khớp quyết định HITL #3 ở `triage.md` mục 3 |
| CK-FINAL-03 | Đạt, một ghi chú | Không có link markdown hỏng (máy kiểm). Bằng chứng ở `defects.md` là đường dẫn trong dấu nháy, không bấm được (F-07). Không còn tên cũ. Riêng tư sạch |
| CK-FINAL-04 | Đạt | Cấu trúc thư mục, cách tách đối chứng âm trên dữ liệu sửa tạm và `compare_draft.py` dùng lại được cho feature sau |
| CK-FINAL-05 | Đạt, một ghi chú | Tài liệu nêu trạng thái hiện tại, có "Lịch sử thay đổi"; README có hai dòng bản công khai và môi trường chạy test. Bảng "Xử lý sau review" để trống ở sáu biên bản (F-05) |
| CK-FINAL-06 | Không đạt | Bốn dòng thiếu ngày xác nhận (F-01) |
| CK-DB-03 | Đạt | Engine, digest, SHA-256 ở hồ sơ lần chạy; migration trên engine đích |
| CK-DB-12 | Đạt | `leftover_disposable` rỗng; `kept` false cho cả hai CSDL của lần chạy |
| CK-DB-13 | Đạt | Không file dữ liệu tải về trong git (`.gitignore` có `/db/downloads/`); bằng chứng bug chỉ có mã |
| CK-DB-14 | Đạt | Cổng `127.0.0.1:55432` trong hồ sơ lần chạy; lệnh ghi chỉ trên CSDL dùng một lần |
| CK-DB-18 | Đạt | Baseline trước và sau bằng nhau ở 16 bảng và danh mục |
| CK-DB-19 | Đạt | Lần chạy qua `--official`; có commit, `code_hash`, digest, SHA-256, baseline, x/N, mã thoát 1 |
| CK-DB-02 | Đạt, một ghi chú | F-04 |

## A. Phát hiện mới

Không có.

## B. Thiếu sót

| # | Vấn đề | Bằng chứng | Mức | Đề xuất |
|---|---|---|---|---|
| F-01 | Một dòng điều kiện xong nhóm 1 chưa đạt, nhưng báo cáo và README khuyến nghị đóng đợt mà không nói điều đó | `q-and-a.md` mục "Cổng ủy quyền": cột "Ngày xác nhận của chủ đồ án" trống ở HITL #0 → #3. `pipeline-principles-core.md` mục 3: cổng chưa có ngày xác nhận thì chưa tính là đóng. CK-FINAL-06. Báo cáo, mục "Tóm tắt": "đóng đợt, bug giữ `Deferred`". `docs/ke-hoach-kiem-thu.md` mục 7 nới tiêu chí kit thành "có ngày xác nhận hay nêu ở 'Cần người duyệt quyết'", không ghi là lệch so với kit | Lớn | Chủ đồ án điền ngày xác nhận, hay quyết rõ việc chưa xác nhận. Trước đó báo cáo và README ghi: "nhóm 1 đạt 5/6 dòng; dòng cổng ủy quyền chờ chủ đồ án, hạn 2026-12-30". Ghi việc kế hoạch mục 7 nới tiêu chí là sai lệch so với kit ở báo cáo mục 6 |
| F-03 | Nhật ký AI dừng ở bước 3 | `docs/ai-log.md` có 4 mục (#1 → #4). Không có mục cho lần chạy chính thức, HITL #3, review defects 3 Lớn (khuôn bug, priority chép từ severity), review cuối. Xử lý B-04 hứa "đưa về kit thành bài học" nhưng nhật ký chưa có. Bài học của báo cáo mục 7 không trỏ mục nào của nhật ký. qa-reviewer mục 8; khung báo cáo hoàn tất mục 7 | Lớn | Thêm mục #5 → #7: lần chạy chính thức và HITL #3; review defects (lỗi gì, vì sao lọt, lần sau soi chỗ nào), RTM không có cột bug (B-04); bài học `code_hash` và `compare_draft.py`. Báo cáo mục 7 trỏ các mục này |
| F-04 | Ràng buộc sẵn có của `rental` không có TC, cũng không có lý do loại | `spec-review.md` mục 1 liệt kê khoá chính, ba khoá ngoại, chỉ mục duy nhất (`rental_date`, `inventory_id`, `customer_id`) của `rental`. Mục 4 cột "Ràng buộc" của `rental` chỉ có TC-005. Dòng `inventory` thì có lý do "khoá ngoại sẵn có, không thuộc rủi ro". DoD nhóm 1 dòng 2; CK-DB-02 | Nhỏ | Thêm vào ô `rental` của `spec-review.md` mục 4 lý do giống dòng `inventory`, hay một TC đọc catalog các ràng buộc này |

## C. Không nhất quán giữa các file

| # | Vấn đề | Bằng chứng | Mức | Đề xuất |
|---|---|---|---|---|
| F-02 | Báo cáo chỉ nêu thiếu lượt 2 ở bước 1, 2 | Luật lượt 2 (`pipeline-principles-core.md` mục 4.2): bước có Lớn thì cần lượt 2 hay mục "Orchestrator tự kiểm". Lớn có ở `review-intake.md` (2), `review-test-design.md` (4), `review-test-impl.md` (6), `review-defects.md` (3). Chỉ `review-script-gen.md` có "Kiểm lại lượt 2". Báo cáo mục 6: "Không có lượt soát độc lập thứ hai cho bước 1, 2". Lượt này đã bù: kiểm lượt 2 của defects ở mục dưới; kiểm lấy mẫu các điểm Lớn của `[0a]`, `[1]`, `[2]` (I-01, I-02, D-01 → D-04, M-00, M-01, M-03 → M-06) thấy đã sửa đúng | Nhỏ | Báo cáo mục 6 ghi đủ bốn bước thiếu lượt 2 và nói review cuối đã kiểm lại phần sửa |
| F-07 | `defects.md` còn lệch nhỏ sau lượt sửa | "Cách tái hiện chung" ghi `psql -X -h 127.0.0.1 -p 55432`, còn đầu mỗi `repro-output.txt` ghi "psql trong container qua TCP". Bằng chứng ở mỗi bug là đường dẫn trong dấu nháy, không phải link. Phần còn lại của B-01 (xem lượt 2) | Nhỏ | Ghi đúng cách đã chạy (hay cả hai cách). Đổi bằng chứng thành link tương đối `[repro.sql](evidence/bugs/BUG-01/repro.sql)` |
| F-08 | Sai lệch ở bước 0 chưa có kết luận | `docs/ai-log.md` #1: sửa một byte của file Chinook đã tải thì `load_snapshot.py` tải lại thay vì dừng, khác ca kiểm âm của `pipeline-database-sql.md` bước 0. Báo cáo mục 6 không nhắc; không thấy ghi đã sửa hay chấp nhận | Nhỏ | Ghi kết luận ở nhật ký (đã sửa, hay chấp nhận kèm lý do) và một dòng ở báo cáo mục 6 |
| F-09 | README nói quá ở hai chỗ | Tiêu đề "Vì sao kết quả không thể xanh giả": kiểm thử không chứng minh được điều đó (nguyên tắc ISTQB thứ nhất). Bảng kết quả ghi AC-9 "Đạt" không kèm giới hạn: TC-020 kiểm cách dùng engine, không phải đối tượng của Pagila (`requirement.md` mục 2, review D-04) | Nhỏ | Đổi thành "Cách đồ án chặn xanh giả"; thêm vào ô AC-9 "kiểm cách dùng giao dịch của engine" |

## D. Sai kỹ thuật / sai chuẩn

| # | Vấn đề | Bằng chứng | Mức | Đề xuất |
|---|---|---|---|---|
| F-05 | Bảng "Xử lý sau review" để trống, nội dung nằm ở mục thứ hai | Sáu biên bản (intake, test-design, test-impl, script-gen, executor, defects): bảng "Xử lý sau review" chỉ có mã, cột xử lý trống; nội dung ở mục "Xử lý phát hiện (lượt sửa của orchestrator)". qa-reviewer mục 7; C-24 | Nhỏ | Gộp về một bảng "Xử lý sau review" ở mỗi biên bản |
| F-06 | Nhãn kết luận ngoài thang | "Đạt có điều kiện" ở `review-intake.md`, `review-test-design.md`, `review-test-impl.md` và lượt 2 của `review-script-gen.md`; thang chỉ có Đạt, Cần sửa, Phải làm lại (`pipeline-principles-core.md` mục 4.2). Theo số Lớn, ba biên bản đầu là "Cần sửa" | Nhỏ | Giữ biên bản như đã ký; ghi vào `docs/ai-log.md` thành bài học cho kit. Lần sau dùng đúng ba nhãn |

## E. Đề xuất quy trình

Không có điểm mới. F-03 và F-06 gom bài học cho kit.

## Kiểm lại lượt 2 của defects

Soát phần sửa ở `d2b43e4` theo bảng xử lý của `review-defects.md`.

| # | Mức lượt 1 | Kết quả | Bằng chứng |
|---|---|---|---|
| B-01 | Lớn | Đóng một phần, còn Nhỏ | Có khối "Đọc nhanh" của cả file, ticket, ngày và người báo, cách tái hiện chung, bước đánh số, lý do severity và priority. Chưa có khối "Đọc nhanh" từng bug, bằng chứng chưa là link, tiêu đề vẫn mức `##` (F-07) |
| B-02 | Lớn | Đã đóng | Priority không còn chép severity: High có P1 ×3, P2 ×1, P3 ×1; Medium có P2, P3. Mỗi bug có một câu lý do theo kế hoạch mục 5.1 |
| B-03 | Nhỏ | Đã đóng | BUG-06 High, lý do "dữ liệu sai về tiền" khớp bảng 5.1; `triage.md` mục 3 khớp |
| B-04 | Lớn | Đóng ở mức ghi lệch, còn một việc | Không sửa `build_rtm.py` (đúng: sửa sẽ đổi `code_hash`). Lệch đã ghi ở `defects.md` "Đọc nhanh" và báo cáo mục 4. Lời hứa đưa thành bài học chưa có trong `docs/ai-log.md` (F-03) |
| B-05 | Nhỏ | Giữ, chấp nhận | RTM do script sinh; lý do đã ghi |
| B-06 | Nhỏ | Đã đóng | `BUG-01/repro-output.txt`: `open_rentals_before` 0, sau 2; `BUG-04`: `negative_payments_before` 0, sau 1; cả hai lần |
| B-07 | Nhỏ | Đã đóng | `BUG-05` output liệt kê bản đĩa 1358, 1435, 2408; `BUG-02` đếm phân vùng có khoá ngoại và thêm nhánh khách mồ côi |
| B-08 | Nhỏ | Đã đóng | Mỗi output có phiên bản máy chủ, tên CSDL, vai `qa_test`; `23503`, `23514` có trong thông báo lỗi |
| B-09 | Nhỏ | Đã đóng | `BUG-03/repro.sql` kiểm `partdefid` và sắp theo tên phân vùng; câu SERIALIZABLE của BUG-01 viết lại theo Q17 |
| B-10 | Nhỏ | Đã đóng | Tiêu đề có tiền tố chức năng; SHA-256 đủ 64 ký tự ở đầu `defects.md` |
| B-11 | Nghi ngờ | Đã đóng | Output mới có tên CSDL dùng một lần khác nhau ở mỗi lần; kết quả khớp mong đợi đã nêu ở lượt 1 |

Kết luận lượt 2 của defects: không còn Lớn ngoài phần B-04 đã chuyển thành F-03.

## Việc cần làm trước khi sang bước sau (xếp theo mức độ)

1. Lớn: F-01 (ghi trạng thái nhóm 1 ở báo cáo, README; chủ đồ án điền ngày xác nhận), F-03 (nhật ký AI #5 → #7).
2. Nhỏ: F-02, F-04 → F-09; sửa cùng lượt nếu rẻ.
3. Sau khi sửa: `check_docs.py` 0 lỗi; qa-reviewer soát lượt 2 phần thay đổi (có Lớn).

**Cổng commit / push**: commit cục bộ các biên bản và phần sửa được phép. Cổng push mở khi F-01 và F-03 đã sửa, lượt 2 không còn Lớn, và chủ đồ án đồng ý push (C-35). Điều kiện xong của feature chỉ đạt khi chủ đồ án điền ngày xác nhận ở bảng "Cổng ủy quyền".

## Xử lý sau review

| Mã | Xử lý |
|---|---|
| F-01 | |
| F-02 | |
| F-03 | |
| F-04 | |
| F-05 | |
| F-06 | |
| F-07 | |
| F-08 | |
| F-09 | |

## Xử lý phát hiện (lượt sửa của orchestrator, 2026-12-23)

| Mã | Xử lý |
|---|---|
| F-01 | Báo cáo và README ghi "nhóm 1 đạt 5/6, dòng ngày xác nhận chờ chủ đồ án, hạn 2026-12-30" và cách hiểu nới hơn của kế hoạch mục 7; ngày do chủ đồ án điền |
| F-02 | Báo cáo mục 6 nêu bốn bước không có lượt soát thứ hai |
| F-03 | `docs/ai-log.md` thêm #5 → #7; báo cáo mục 7 trỏ tới |
| F-04 | `spec-review.md` mục 4 ghi lý do của ràng buộc sẵn có của `rental` |
| F-05 | Bảng "Xử lý sau review" trỏ tới mục "Xử lý phát hiện" ở cuối file |
| F-06 | Ghi bài học cho kit (`docs/ai-log.md` #7); giữ nguyên các review đã ký |
| F-07 | `defects.md` sửa cách chạy psql cho khớp lần tái hiện; bằng chứng thành link tương đối |
| F-08 | `docs/ai-log.md` #1 và báo cáo mục 6 ghi kết luận ca kiểm âm của bước 0 |
| F-09 | README nói rõ "các cách xanh giả đã biết" và giới hạn; AC-9 ghi TC-020 kiểm engine |

## Kiểm lại lượt 2

Soát phần thay đổi chưa commit trên `d2b43e4` (`git diff`) theo từng phát hiện, cùng thay đổi severity, priority sau review PM đóng đợt. Kết luận lượt 2: **Đạt**. Không còn Nghiêm trọng hay Lớn. Còn mở: Nhỏ 3 (L2-01, L2-02, L2-04), Nghi ngờ 1 (L2-03).

Cách kiểm: đọc `git diff` của 13 file đã sửa; `check_docs.py` 0 lỗi, 0 cảnh báo; tìm trong mọi tài liệu của đồ án chỗ còn ghi severity, priority cũ; đọc hồ sơ lần nháp `run-20261223T115020Z` ở thư mục nháp; xem trạng thái container bằng `docker ps` (không kết nối CSDL).

### Kiểm từng phát hiện

| # | Kết quả | Bằng chứng |
|---|---|---|
| F-01 | Đã đóng | Báo cáo mục "Tóm tắt" mở đầu bằng "nhóm 1 đạt 5/6", dòng ngày xác nhận chờ chủ đồ án (hạn 2026-12-30), ghi rõ kế hoạch mục 7 nới hơn kit. Bảng "Tiêu chí kết thúc" có dòng "Không đạt". README thêm dòng "Điều kiện" cùng nội dung. Mục 8: "đóng đợt … sau khi chủ đồ án xác nhận". Ngày xác nhận để trống có chủ đích, nêu ở "Cần người duyệt quyết" |
| F-02 | Đã đóng | Báo cáo mục 6 nêu `[0a]`, 1, 2, 6 không có lượt soát thứ hai |
| F-03 | Đã đóng, còn Nhỏ | `docs/ai-log.md` có #5 → #7 (lần chính thức và review defects, CI, bài học `code_hash` và "Đạt có điều kiện"); báo cáo mục 7 trỏ #2, #5 → #7. Còn lỗi trình bày (L2-01) |
| F-04 | Đã đóng | `spec-review.md` mục 4 thêm lý do cho ràng buộc sẵn có của `rental`; `qa-runs/example/test-cases.csv` TC-001 (khoá ngoại `inventory`), TC-002 (ghi trùng lượt thuê) khớp lời dẫn |
| F-05 | Đóng một phần | `review-intake.md`, `review-test-design.md`, `review-test-impl.md` trỏ tới mục "Xử lý phát hiện". `review-script-gen.md`, `review-executor.md`, `review-defects.md` vẫn để trống bảng (L2-02) |
| F-06 | Đã đóng | Bài học ở `docs/ai-log.md` #7; biên bản đã ký giữ nguyên |
| F-07 | Đã đóng | `defects.md` ghi cả hai cách chạy psql, khớp đầu `repro-output.txt`; bằng chứng BUG-01 → BUG-04 thành link tương đối. BUG-05 → BUG-07 dẫn `repro.sql` ở dòng bước: chấp nhận |
| F-08 | Đã đóng | `docs/ai-log.md` #1 và báo cáo mục 6 ghi kết luận: tải lại thay vì dừng, không nạp dữ liệu sai, ca kiểm âm như mô tả không đỏ |
| F-09 | Đã đóng | README nói "các cách xanh giả đã biết" kèm giới hạn còn lại; ô AC-9 ghi TC-020 kiểm hành vi giao dịch của engine. Tiêu đề mục giữ "không thể xanh giả": chấp nhận vì thân mục đã nêu giới hạn |

### Severity, priority mới

| Bug | `defects.md` | `triage.md` mục 3 | Báo cáo | README | Kết quả |
|---|---|---|---|---|---|
| BUG-04 | High P1, lý do mới | High; P1 theo PM-C-02 | High P1 | High | Khớp |
| BUG-06 | Critical P3, lý do theo kế hoạch 5.1 "sai tiền đã ghi" | Critical P3 | Critical P3 | "1 Critical" | Khớp |

- Không còn chỗ nào ghi BUG-04 P2 hay BUG-06 High, trừ dòng lịch sử cũ của `defects.md` (đúng, là lịch sử).
- Báo cáo mục 4: Critical 1, High 4, Medium 2, Low 0; tổng 7, khớp `defects.md`.
- Critical đi cùng P3 có lý do riêng (dữ liệu lịch sử của bản chụp, không có đội sửa): severity tách khỏi priority đúng C-16.

### Phát hiện mới ở lượt 2

| # | Vấn đề | Bằng chứng | Mức | Đề xuất |
|---|---|---|---|---|
| L2-01 | Nhật ký AI lệch thứ tự, bảng lịch sử lệch cột | `docs/ai-log.md` "Tổng hợp": #5 → #7 đứng trước #4. "Lịch sử thay đổi" có tiêu đề hai cột, dòng mới ba ô | Nhỏ | Xếp #4 trước #5; thêm cột "Lý do" vào tiêu đề bảng lịch sử |
| L2-02 | Ba biên bản còn bảng "Xử lý sau review" trống | `review-script-gen.md`, `review-executor.md`, `review-defects.md` (phần còn lại của F-05) | Nhỏ | Trỏ tới mục "Xử lý phát hiện" như ba biên bản kia |
| L2-03 | Cách đáp ứng C-35 trong kế hoạch khác `CLAUDE.md` | `docs/ke-hoach-kiem-thu.md` mục 10: lời giao việc "cho phép commit và push ở mỗi mốc (C-35 được đáp ứng bằng lời cho phép đó)". `CLAUDE.md` mục Git: "Hỏi chủ đồ án trước mỗi push (C-35)". Reviewer không thấy được lời giao việc gốc | Nghi ngờ | Cách kiểm: chủ đồ án xác nhận lời cho phép; đúng thì sửa `CLAUDE.md` cho khớp, không thì bỏ câu khỏi kế hoạch |
| L2-04 | Báo cáo ghi việc dọn môi trường như đã làm | Phụ lục báo cáo: "Dọn sau đợt: `docker … compose down -v` …". Lúc soát container `qa-db` vẫn chạy (`docker ps`: Up). Ý "không còn CSDL dùng một lần" đúng với hồ sơ lần chạy | Nhỏ | Ghi "lệnh dọn chạy khi đợt đóng", hay chạy lệnh rồi ghi kết quả |

### Kết luận lượt 2 và cổng commit / push

- Kết luận: **Đạt**. Chỉ còn Nhỏ và một Nghi ngờ không liên quan oracle hay số test đã chạy.
- Cổng commit: mở. L2-01, L2-02, L2-04 sửa cùng commit nếu rẻ.
- Cổng push: mở về chất lượng. Theo `CLAUDE.md`, vẫn hỏi chủ đồ án trước khi push, trừ khi chủ đồ án xác nhận lời cho phép ở L2-03.
- Điều kiện xong nhóm 1: 5/6. Dòng còn lại chờ chủ đồ án điền ngày xác nhận ở bảng "Cổng ủy quyền" (hạn 2026-12-30); để trống có chủ đích và đã nêu đúng ở báo cáo, README, "Cần người duyệt quyết".
