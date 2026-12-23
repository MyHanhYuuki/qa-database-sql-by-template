# Review: completion, đợt 20261223

Biên bản review bước `[9]` báo cáo hoàn tất `docs/test-completion-report-20261223.md` của đợt 2026-12-23.

- **Ngày · Reviewer**: 2026-12-23 · qa-reviewer
- **Phiên bản soát**: `d2b43e4`
- **Kết luận**: Cần sửa. Mọi con số trong báo cáo khớp nguồn. Còn một điểm Lớn sửa được cục bộ: thiếu bảng đánh giá tiêu chí kết thúc, nên việc một dòng nhóm 1 chưa đạt không hiện ra.
- **Số phát hiện**: Nghiêm trọng 0, Lớn 1, Nhỏ 8, Nghi ngờ 1
- **Phạm vi · Nguồn đối chiếu**: báo cáo hoàn tất; `run-results/run-20261223T114604Z.json`, `rtm.md`, `defects.md`, `triage.md`, `test-cases.csv`, `viewpoint.csv`, `q-and-a.md`; khung `template-test-completion-report-core.md`

## Phạm vi và cách kiểm

- Đọc hết báo cáo, đối chiếu từng con số với file nguồn (bảng dưới). Không kết nối CSDL.
- Đối chiếu khung báo cáo với `docs/qa-kit/template-test-completion-report-core.md` và `pipeline-database-sql.md` mục 4 (bước 9), 10.
- Người lập là orchestrator, người soát là qa-reviewer trong ngữ cảnh riêng: tách vai đúng cách dùng ý 6 của khung.

### Đối chiếu số liệu

| Số trong báo cáo | Nguồn | Kết quả |
|---|---|---|
| 25 TC, 29 test, 21 đạt, 8 đỏ | hồ sơ lần chạy: `collected` 29, `results` 21 passed, 8 failed; `test-cases.csv` 25 dòng | Khớp |
| 6/11 AC đạt; bảng AC mục 3 | `rtm.md` mục "Theo AC" | Khớp từng dòng |
| Baseline sau bằng trước | `baseline_diff` rỗng | Khớp |
| 0/20, 20/20, 20/20, N = 20 | `repeats` của hồ sơ lần chạy | Khớp |
| 6/6 bất biến có đối chứng âm đỏ; INV-02 ba nhánh | `properties.negative_control` của TC-006, 016 (3 bản ghi), 017, 018, 019, 024 | Khớp |
| 2 908, 5, 14 665 vi phạm | `triage.md` mục 2, `repro-output.txt` của BUG-05 → BUG-07 | Khớp |
| 49/55 phân vùng thiếu khoá ngoại | `spec-review.md` O-10, `BUG-02/repro-output.txt` | Khớp |
| Severity × priority: High 5 (P1 ×3, P2, P3), Medium 2 (P2, P3) | `defects.md` bảng Bug | Khớp |
| 30 viewpoint, 27 trong phạm vi có TC, 3 ngoài | `viewpoint.csv`, `test-cases.csv` cột `viewpoint_id` (tự đếm) | Khớp |
| 16 bảng gốc, 122 209 dòng | `baseline_before` (16 bảng, bỏ dòng danh mục); log nạp của CI | Khớp |
| Engine, digest, SHA-256, Python 3.12.10, pytest 9.2.0, psycopg 3.3.10 | `server`, `image`, `datasets`, `versions` của hồ sơ lần chạy | Khớp |
| CI xanh trên `bc2f705` (ở README) | `checks` run 51325347093, `gitleaks` run 51325347139: thành công; `headSha` `bc2f705` | Khớp |

## Checklist

| Mã | Kết quả | Bằng chứng |
|---|---|---|
| CK-CR-01 | Không đạt | Thiếu bảng "Exit criteria in detail" (R-01); bảng kết quả mục 3 không theo cột của khung (R-02); mục 6 thiếu vài sai lệch (R-06) |
| CK-CR-02 | Đạt, một ghi chú | Số liệu lấy từ hồ sơ lần chạy, RTM sinh bằng script, `defects.md`; không tỉ lệ nào có mẫu số 0. Khuyến nghị đặt đầu báo cáo, nhưng thiếu trạng thái nhóm 1 (R-01) |
| CK-CR-03 | Không đạt | Mở đầu có "Người viết", "Người duyệt", không có "Người soát"; chưa có ngày duyệt của chủ đồ án (R-03) |
| CK-DB-21 | Đạt | Bảng phủ đối tượng × loại kiểm có ở mục 1, lý do ô "–" trỏ `spec-review.md` mục 4; mục 9 có phần chưa phủ |
| Bước 9, mục 10 của pipeline | Đạt một phần | Có bảng môi trường ở đầu, bảng phủ, danh sách bất biến kèm kết quả, mục "Cải tiến trong tương lai". Chưa ghi kết quả dọn CSDL dùng một lần, container, volume (R-09) |

## A. Phát hiện mới

Không có.

## B. Thiếu sót

| # | Vấn đề | Bằng chứng | Mức | Đề xuất |
|---|---|---|---|---|
| R-01 | Không có bảng đánh giá tiêu chí kết thúc; khuyến nghị đóng đợt mà không nói một dòng nhóm 1 chưa đạt | Khung mục 6 "Exit criteria in detail" và cách dùng ý 8: cổng ủy quyền chưa có ngày xác nhận thì nhóm 1 chưa đạt. `q-and-a.md` "Cổng ủy quyền": cột ngày xác nhận trống cả bốn dòng. Báo cáo mục "Tóm tắt": "đóng đợt"; mục 8: "Đóng đợt với 4 bug …". Kế hoạch mục 7 nới tiêu chí này mà báo cáo không ghi là lệch so với kit | Lớn | Thêm bảng Tiêu chí / Mục tiêu / Thực tế / Đạt cho sáu dòng nhóm 1; dòng cổng ủy quyền ghi "Không đạt, chờ chủ đồ án, hạn 2026-12-30"; nhóm 2 "không áp dụng". Đưa một câu về trạng thái này lên đầu mục "Tóm tắt" |
| R-04 | Mục 2 thiếu dòng bản công khai để tham khảo | Khung mục 2 cần hai dòng: bản công khai (link repo) và môi trường chạy test. Báo cáo chỉ ghi commit Pagila trong bảng môi trường, không có link repo | Nhỏ | Thêm hai dòng như README mục "Hệ thống được test" |
| R-05 | Mục 9 và mục 8 chưa theo khung | Bảng mục 9 chỉ có cột "Việc", "Lý do": thiếu "Điều kiện trước khi làm", "Ước lượng", chưa xếp theo rủi ro. Mục 8 không có dòng "Đợt sau" trỏ mục 9 (cách dùng ý 9) | Nhỏ | Thêm hai cột, xếp theo rủi ro (ràng buộc thiếu về tiền lên đầu); thêm dòng "Đợt sau" |
| R-09 | Phụ lục và vài phần nhỏ thiếu so với khung | Phụ lục thiếu commit SHA của lần chạy làm căn cứ, kết quả dọn dữ liệu và môi trường (`leftover_disposable` rỗng; container, volume đã huỷ hay chưa, `pipeline-database-sql.md` mục 10), link bằng chứng. Mục 4 bỏ hàng Critical, Low (0). "Lịch sử thay đổi" thiếu cột "Lý do" | Nhỏ | Bổ sung theo khung |

## C. Không nhất quán giữa các file

| # | Vấn đề | Bằng chứng | Mức | Đề xuất |
|---|---|---|---|---|
| R-03 | Mở đầu nói như đã có xác nhận | "Người duyệt: chủ đồ án (đợt này: theo ủy quyền, PM + QA xác nhận)". Lúc soát chưa có ngày xác nhận nào; biên bản PM đóng đợt chưa được commit. Không có nhãn "Người soát" | Nhỏ | Ghi "Người lập: orchestrator · Người soát: qa-reviewer (`reviews/review-completion-20261223.md`) · Người duyệt: chủ đồ án, chưa duyệt" và cập nhật khi có ngày |
| R-06 | Mục 6 thiếu hoặc ghi lệch vài sai lệch | (1) "Không có lượt soát độc lập thứ hai cho bước 1, 2": thực tế thiếu ở cả `[0a]` và `[6]` (review-final F-02). (2) "1 lần sau để kiểm `compare_draft.py` (1 lỗi script ở TC-023 …)": theo `triage.md` mục 1, lỗi TC-023 ở lần nháp thứ 2, trước lần chính thức; câu hiện tại gán nhầm. (3) Chưa nêu sai lệch bước 0 của `load_snapshot.py` (`docs/ai-log.md` #1; review-final F-08). (4) Chưa nêu kế hoạch mục 7 nới tiêu chí cổng ủy quyền so với kit (R-01). (5) Bốn lần nháp cả feature trước lần chính thức; pipeline bước 3 ghi "tối đa 2 lần mỗi TC": nên nói rõ giới hạn hiểu là 2 vòng sửa mỗi TC | Nhỏ | Sửa câu (1), (2); thêm dòng cho (3), (4), (5) |
| R-07 | Tóm tắt ghi AC-9 đạt mà không kèm giới hạn | Mục "Tóm tắt": "thuê và trả tiền trong một giao dịch … đều đạt". Mục 3 lại nói TC-009, TC-020 "không tính là bằng chứng về đối tượng của Pagila" | Nhỏ | Thêm vào câu tóm tắt "(kiểm cách dùng giao dịch của engine)"; README sửa cùng (review-final F-09) |

## D. Sai kỹ thuật / sai chuẩn

| # | Vấn đề | Bằng chứng | Mức | Đề xuất |
|---|---|---|---|---|
| R-02 | Bảng kết quả mục 3 không theo cột của khung | Khung: TC, Passed, Known bug, Failed (unexpected), Flaky, Blocked / Not run, AC covered, AC met, Run time. Báo cáo chỉ có bảng AC. Số theo TC tự đếm: 25 TC, 17 đạt, 8 đỏ (đều là bug đã ghi: 5 `real-bug`, 3 `data-issue`), 0 đỏ ngoài dự kiến, 0 flaky, 0 chưa chạy; AC có TC 11/11, AC đạt 6/11; thời gian chạy 39 s (11:46:04 → 11:46:43 UTC) | Nhỏ | Thêm một bảng theo khung với các số trên, giữ bảng AC |
| R-08 | Bài học mục 7 không trỏ nhật ký AI; dòng "Khung" lệch khung của kit | Khung mục 7: "bài học, trỏ mục `docs/ai-log.md`"; nhật ký chưa có các bài học này (review-final F-03). Dòng "Khung" ghi ISO/IEC/IEEE 29119-3, trong khi khung của kit đối chiếu ISTQB CTFL v4.0.1 mục 5.3.2 | Nhỏ | Trỏ từng bài học tới mục nhật ký mới; ghi đúng khung đã dùng |

## E. Đề xuất quy trình

| # | Vấn đề | Bằng chứng | Mức | Đề xuất |
|---|---|---|---|---|
| R-10 | Lần nháp sau lần chính thức không có bản ghi trong repo | Báo cáo mục 6 ghi "1 lần sau để kiểm `compare_draft.py`". `triage.md` mục 1 chỉ liệt kê 4 lần nháp trước lần chính thức; `test-results/` không commit. Lần nháp trên CI (`run-20261223T115235Z`) là của CI, không phải lần này | Nghi ngờ | Cách kiểm: thêm dòng của lần nháp này (mã, số test, kết quả) vào `triage.md` mục 1; không tìm được bản ghi thì bỏ câu khỏi báo cáo |

## Việc cần làm trước khi sang bước sau (xếp theo mức độ)

1. Lớn: R-01, thêm bảng tiêu chí kết thúc và trạng thái nhóm 1 lên đầu báo cáo.
2. Nhỏ: R-02 → R-09; sửa cùng lượt.
3. Nghi ngờ: R-10.
4. Sau khi sửa: `check_docs.py` 0 lỗi; qa-reviewer soát lượt 2 phần thay đổi; chủ đồ án duyệt và ghi ngày ở mở đầu báo cáo.

## Xử lý sau review

| Mã | Xử lý |
|---|---|
| R-01 | |
| R-02 | |
| R-03 | |
| R-04 | |
| R-05 | |
| R-06 | |
| R-07 | |
| R-08 | |
| R-09 | |
| R-10 | |

## Xử lý phát hiện (lượt sửa của orchestrator, 2026-12-23)

| Mã | Xử lý |
|---|---|
| R-01 | Thêm trạng thái đóng đợt ở đầu tóm tắt và bảng tiêu chí kết thúc (dòng ngày xác nhận: Không đạt; nhóm 2: không áp dụng) |
| R-02 | Thêm bảng kết quả (17/8 TC, 21/8 test, 0 bất ngờ, 0 chập chờn, 11/11, 6/11, 39 s) |
| R-03 | Đầu báo cáo có người soát; người duyệt ghi "chưa duyệt" |
| R-04 | Mục 2 thêm link bản công khai |
| R-05 | Mục 9 thêm cột điều kiện, ước lượng, sắp theo rủi ro; mục 8 thêm "Đợt sau" |
| R-06 | Mục 6 sửa: bốn bước thiếu lượt 2, lỗi TC-023 ở lần nháp 2, ca kiểm âm bước 0, tiêu chí nới, cách hiểu "2 lần nháp mỗi TC" |
| R-07 | Tóm tắt ghi giới hạn của TC-020 |
| R-08 | Mục 7 trỏ ai-log; dòng "Khung" sửa |
| R-09 | Phụ lục thêm commit, CI, bằng chứng, dọn môi trường; mục 4 thêm Critical, Low; lịch sử có cột lý do |
| R-10 | `triage.md` mục 1 thêm lần nháp sau lần chính thức |

## Kiểm lại lượt 2

Soát phần thay đổi chưa commit của báo cáo trên `d2b43e4` theo từng phát hiện. Kết luận lượt 2: **Đạt**. Không còn Nghiêm trọng hay Lớn. Còn mở: Nhỏ 1 (phần còn lại của R-09, cùng chỗ với L2-04 của review cuối).

Cách kiểm: đọc `git diff` của báo cáo; đối chiếu số mới với hồ sơ lần chạy, `defects.md`, `triage.md`; đọc hồ sơ lần nháp `run-20261223T115020Z` ở thư mục nháp; `check_docs.py` 0 lỗi.

| # | Kết quả | Bằng chứng |
|---|---|---|
| R-01 | Đã đóng | Mục "Tóm tắt" mở đầu bằng trạng thái đóng đợt (nhóm 1 đạt 5/6, dòng ngày xác nhận chờ chủ đồ án, hạn 2026-12-30) và ghi kế hoạch mục 7 nới hơn kit. Bảng "Tiêu chí kết thúc" có Mục tiêu / Thực tế / Đạt cho sáu dòng; dòng ngày xác nhận "Không đạt"; nhóm 2 "không áp dụng". Thêm "Điều kiện của kết luận" về Q1, Q8, Q11, Q12 |
| R-02 | Đã đóng | Bảng kết quả: 17/8 TC, 21/8 test, 0 bất ngờ, 0 chập chờn, 11/11 và 6/11 AC, 39 s; tự đếm lại khớp |
| R-03 | Đã đóng | Mở đầu có "Người soát" (qa-reviewer, project-manager) và "Người duyệt: chủ đồ án, chưa duyệt (hạn xác nhận 2026-12-30)" |
| R-04 | Đã đóng | Mục 2 có link repo Pagila và giấy phép |
| R-05 | Đã đóng | Mục 9 có cột "Điều kiện trước khi làm", "Ước lượng", sắp theo rủi ro; mục 8 có dòng "Đợt sau" |
| R-06 | Đã đóng | Mục 6: bốn bước thiếu lượt 2; lỗi TC-023 ở lần nháp 2, sửa ở lần 3; ca kiểm âm của bước 0; tiêu chí nới; "2 lần mỗi TC" hiểu là 2 vòng sửa; thêm ngân sách thực tế |
| R-07 | Đã đóng | Tóm tắt ghi giới hạn của TC-020 |
| R-08 | Đã đóng | Mục 7 trỏ `docs/ai-log.md` #2, #5 → #7; dòng "Khung" ghi khung của kit theo ISTQB CTFL v4.0.1 mục 5.3.2 |
| R-09 | Đóng một phần, còn Nhỏ | Phụ lục có commit gốc `fad9a28`, commit kết quả `bc2f705`, mã hai lần CI, đường dẫn bằng chứng; mục 4 có hàng Critical, Low; lịch sử có cột "Lý do". Câu dọn môi trường ghi như đã làm, trong khi container `qa-db` còn chạy lúc soát: ghi "chạy khi đợt đóng" hay chạy rồi ghi kết quả |
| R-10 | Đã đóng | `triage.md` mục 1 thêm `run-20261223T115020Z`; hồ sơ nháp: `mode` draft, commit `fad9a28`, 21 passed, 8 failed, `valid` true, baseline =, x/N 0/20, 20/20, 20/20 |

### Số liệu mới sau review PM đóng đợt

- Mục 4: Critical 1 (BUG-06, P3), High 4 (BUG-01 → BUG-04, đều P1), Medium 2 (BUG-05 P2, BUG-07 P3), Low 0; tổng 7. Khớp `defects.md` và `triage.md` mục 3.
- Tóm tắt ghi BUG-06 Critical theo kế hoạch 5.1 ("sai tiền đã ghi"); mục 8 vẫn "4 bug sản phẩm High", đúng.
- "x/N giống nhau ở 5 lần nháp": khớp năm dòng của `triage.md` mục 1.

### Kết luận lượt 2

- Kết luận: **Đạt**. Báo cáo theo khung, số liệu khớp nguồn, trạng thái chưa đạt của nhóm 1 nêu ở đầu.
- Cổng commit: mở. Cổng push: theo kết luận lượt 2 của review cuối (theo `CLAUDE.md` vẫn hỏi chủ đồ án trước khi push; xem L2-03 ở review cuối).
- Còn chờ chủ đồ án, để trống có chủ đích: ngày xác nhận ở bảng "Cổng ủy quyền"; xác nhận Q1, Q8, Q11, Q12, Q19, Q22; duyệt báo cáo và ghi ngày ở mở đầu.
