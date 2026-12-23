# Review: defects, pagila-rental-payment

Biên bản review bước `[6]` bug report và bước `[7]` RTM của feature pagila-rental-payment.

- **Ngày · Reviewer**: 2026-12-23 · qa-reviewer
- **Phiên bản soát**: `bc2f705`
- **Kết luận**: Cần sửa. Nhãn và số liệu đúng, repro viết tay độc lập và nhất quán với lần chạy. Còn ba điểm Lớn: `defects.md` thiếu khối "Đọc nhanh" và nhiều trường của khuôn, priority chép lại từ severity, RTM không có cột bug.
- **Số phát hiện**: Nghiêm trọng 0, Lớn 3, Nhỏ 7, Nghi ngờ 1
- **Phạm vi · Nguồn đối chiếu**: `defects.md`, `evidence/bugs/BUG-01` → `BUG-07` (`repro.sql`, `repro-output.txt`), `rtm.md`, `scripts/build_rtm.py`; đối chiếu `triage.md`, `run-results/run-20261223T114604Z.json` và `.log`, `test-cases.csv`, `requirement/requirement.md`, `q-and-a.md`, `docs/ke-hoach-kiem-thu.md` mục 5.1

## Phạm vi và cách kiểm

- Máy kiểm: `check_docs.py` 0 lỗi, 0 cảnh báo. Sinh lại RTM: `git diff --stat` rỗng, `rtm.md` không đổi.
- Đọc đủ `defects.md`, 7 `repro.sql` và 7 `repro-output.txt` (mỗi file hai lần chạy).
- Tự đối chiếu: 7 bug khớp 7 ứng viên ở `triage.md` mục 3 (mã, TC, AC, severity). Số 2 908, 5, 14 665, 3 bản đĩa hai lượt mở, `23514`, `23503`, `22003` khớp `.log` và output repro. Kết quả hai lần chạy giống nhau từng dòng; `payment_id 102095` (BUG-04) và `rental_id 92559` (BUG-02) trùng ở cả hai lần, phù hợp với CSDL mới mỗi lần.
- RTM: tự đối chiếu 25 TC, 11 AC; 8 TC Failed (005, 006, 007, 013, 014, 015, 017, 018) và 21 test Passed khớp hồ sơ lần chạy; AC-3, 5, 6, 7, 8 "Không đạt" đúng theo TC của từng AC.
- Quét thông tin cá nhân và đường dẫn máy ở `defects.md`, `evidence/`, `.log`, `.json`: sạch. Chỉ có mã khách (số), không có tên hay email.
- Không tự chạy repro (không kết nối CSDL); xem B-11.

## Checklist

| Mã | Kết quả | Bằng chứng |
|---|---|---|
| CK-DB-20 | Đạt có điều kiện | Có engine, phiên bản, SHA-256 (rút gọn, B-10), mức cô lập, SQL tối thiểu viết tay, hai lần chạy. Còn thiếu trạng thái "trước" ở BUG-01, BUG-04 (B-06) |
| CK-DEF-01 | Không đạt | Repro chạy được, nhưng `defects.md` không có điều kiện trước và các bước đánh số (B-01) |
| CK-DEF-02 | Đạt | Mong đợi trích AC và Qn (AC-3 (b)/Q1, AC-7/Q12, AC-5/Q11, Q23, AC-6/Q8, AC-3 (a), AC-8); thực tế là số đo và thông báo lỗi thật. Một chỗ diễn giải quá (B-09) |
| CK-DEF-03 | Không đạt | Severity khớp `triage.md`; priority sao chép từ severity, không lý do từng bug (B-02, B-03) |
| CK-DEF-04 | Không đạt | Tiêu đề không có tiền tố `[Chức năng]` (B-10) |
| CK-DEF-05 | Đạt có điều kiện | Môi trường, tần suất (2/2; x/N trích từ lần chạy), TC, AC có đủ; link tới evidence chỉ là lời văn, không phải link mở được (B-01) |
| CK-DEF-06 | Đạt có điều kiện | Repro tách khỏi code test (truy vấn khác đường). Biến thể có ở `defects.md`, nhưng vài biến thể chỉ có nguồn là test (B-07) |
| CK-DEF-07 | Không đạt | Số liệu RTM khớp lần chạy; bug không có trong RTM (B-04) |
| CK-DEF-08 | Không áp dụng | Topic không có `test.fail()`, cổng, tag; kế hoạch 5.1 giữ test đỏ, không `xfail`. Đã kiểm: lần chạy có 0 xfailed |

## Kiểm severity và nhãn

| Bug | Severity theo bảng 5.1 | Kết quả kiểm |
|---|---|---|
| BUG-01 | High (tồn kho sai) | Đúng |
| BUG-02 | High (ghi được thanh toán mồ côi, tiền) | Đúng |
| BUG-03 | High (chặn thu tiền, thao tác chính) | Đúng |
| BUG-04 | High (ghi dữ liệu sai về tiền) | Đúng |
| BUG-05 | Medium | Chấp nhận: tồn kho lịch sử, không ghi thêm được; lý do có ở `triage.md` |
| BUG-06 | Medium | Lý do mâu thuẫn bảng (B-03) |
| BUG-07 | Medium | Chấp nhận: số tiền không sai; 14 665 dòng (khoảng 29% thanh toán) lệch thời điểm, ảnh hưởng thống kê theo tháng, nên Medium hợp lý hơn Low |

Nhãn `real-bug` / `data-issue` đã kiểm ở `review-executor.md`. Cách nói "lệch so với ticket mô phỏng, không phải lỗi được tác giả Pagila công nhận, không báo ngược" ở đầu `defects.md` trung thực và đủ.

## A. Phát hiện mới

Không có.

## B. Thiếu sót

| # | Vấn đề | Bằng chứng | Mức | Đề xuất |
|---|---|---|---|---|
| B-01 | `defects.md` thiếu khối "Đọc nhanh" (bắt buộc) và nhiều trường của khuôn | `bug-reporter.md` mục 2, 4b: mỗi bug có khối "Đọc nhanh" (Ở đâu / Vấn đề, bảng Mong đợi ↔ Hiện trạng), ngày thấy lỗi và người báo, điều kiện trước, các bước đánh số, Severity / Priority kèm lý do, Evidence là link; bảng tổng hợp có cột Ticket và cột Bug dạng `[BUG-xx](#…)`. Cả 7 mục đều chỉ có đoạn Mong đợi / Thực tế / Tái hiện văn xuôi; tiêu đề mức `##` thay vì `###`. `check_docs` không bắt mục này | Lớn | Thêm cho mỗi bug: khối "Đọc nhanh", điều kiện trước (CSDL mới từ template `pagila`, vai `qa_test`), các bước (chạy `repro.sql`), link `evidence/bugs/BUG-xx/repro.sql` và `repro-output.txt`, severity / priority kèm lý do; thêm cột Ticket (`[id_bug_n]`), cột Bug dạng link, mục "Khi log ticket thật". Nếu topic CSDL cố ý bỏ một trường, ghi ngoại lệ ở đầu file |
| B-02 | Priority sao chép từ severity | Bảng ở `defects.md`: 4 High đều P1, 3 Medium đều P3, không bug nào P2; `triage.md` mục 3 chỉ ghi "priority P1 / P3" không lý do. `rules-core.md` C-16: hai cột luôn trùng là dấu hiệu một quyết định chép hai lần (LC-19). Bảng 5.1: P1 là "sửa trước khi dùng luồng cho tiền thật": BUG-01 (tồn kho, tránh được ở SERIALIZABLE) và BUG-06 (5 dòng) có thể không cùng mức với BUG-02, 03, 04 (tiền) | Lớn | Chấm lại từng bug theo bảng 5.1, ghi một câu lý do mỗi bug; bug nào giữ P1 vì sao, bug nào đổi sang P2 thì ghi ở "Lịch sử thay đổi". Ghi rõ P1 đi cùng `Deferred` nghĩa là gì ("phải sửa trước khi dùng cho tiền thật; chưa có đội sửa") |
| B-04 | RTM không có cột bug, không có trạng thái bug | `scripts/build_rtm.py` không đọc `defects.md`; `rtm.md` không có cột bug. `pipeline-database-sql.md` mục "Bước 7, 8, 9": RTM là AC → TC → lần chạy → kết quả → bug. CK-DEF-07: bug gắn đúng AC; bug `Deferred` ở dòng riêng. Người đọc `rtm.md` thấy AC-3 "Không đạt" mà không biết ứng với BUG nào, trạng thái gì | Lớn | Thêm cột "Bug" (mã và trạng thái) vào cả hai bảng, dòng tổng bug đang mở / `Deferred`, đọc từ bảng của `defects.md` (cột AC, TC); thêm ca test đơn vị; bug không có TC hay AC khớp thì báo. Không sửa tay `rtm.md`. Nếu quyết định không đưa bug vào RTM thì sửa câu ở pipeline và ghi vào `docs/ai-log.md` để mang về kit |
| B-06 | Repro thiếu trạng thái "trước" | BUG-01: `defects.md` ghi "lượt mở 0 → 2" nhưng `repro-output.txt` chỉ có số sau (2). BUG-04: chỉ có `negative_payments = 1`, không có số trước. DB-21, CK-DB-20 đòi trước / sau | Nhỏ | Thêm `select count(*)` trước lệnh `insert` ở BUG-01, BUG-04 và chạy lại 2 lần. BUG-05 → 07 chỉ đọc, không cần |
| B-07 | Vài số liệu và biến thể trong `defects.md` không có trong output repro | BUG-05: bản đĩa 1358, 1435, 2408 và "lượt cũ từ 2022-02-14" không có trong output (chỉ có số 3). BUG-02: "49/55", và biến thể khách, nhân viên không có chỉ từ TC-015 (`.log`); repro chỉ thử `rental_id`, không đếm phân vùng. BUG-01: biến thể đồng thời 0/20 và SERIALIZABLE 20/20 chỉ từ TC-007, TC-008. BUG-04: repro thử một phân vùng | Nhỏ | Thêm vào repro truy vấn liệt kê 3 bản đĩa và ngày, `count(*)` phân vùng và phân vùng có khoá ngoại, một ca `customer_id` và `staff_id` không có; hoặc ghi rõ nguồn từng con số ("TC-015, `run-20261223T114604Z`") |
| B-08 | `repro-output.txt` không tự ghi môi trường và mã lỗi | Dòng "Lần 1: CSDL mới sao từ template pagila…" là chú thích tay; không có `version()`, `current_database()`, `current_user`. BUG-02, 03: output chỉ có thông báo, không có SQLSTATE, trong khi `defects.md` ghi `23503`, `23514` | Nhỏ | Thêm đầu mỗi `repro.sql`: `select version(), current_database(), current_user;`; thêm `\set VERBOSITY verbose` để in SQLSTATE |
| B-09 | Truy vấn "phân vùng cuối" của BUG-03 mong manh; diễn giải quá ở BUG-01 | `max(pg_get_expr(...))` lấy chuỗi lớn nhất, chữ `DEFAULT` xếp trước `FOR`, nên một phân vùng mặc định sẽ không hiện ra; ý "không có phân vùng mặc định" thực tế do lệnh insert lỗi chứng minh, không phải truy vấn này. BUG-01: "AC-3 (b) đòi CSDL chặn ở mọi mức" không có trong AC; Q17 chấp nhận `40001` ở SERIALIZABLE | Nhỏ | Liệt kê mọi phân vùng kèm cận (`order by`), hoặc bỏ chữ "cuối"; đổi câu BUG-01 thành "lượt thuê mở thứ hai tuần tự (TC-005) được nhận ở mọi mức; ở SERIALIZABLE TC-008 đạt theo Q17" |
| B-10 | Tiêu đề, định dạng, SHA-256 | Tiêu đề không có tiền tố `[Chức năng]` (CK-DEF-04, ví dụ `[payment] amount nhận số âm`). Đầu file chỉ ghi SHA-256 rút gọn 8 ký tự (`071ee940…`); đủ 64 ký tự có ở hồ sơ `.json` | Nhỏ | Thêm tiền tố; ghi đủ SHA-256 hay trỏ `db/snapshots.json` và hồ sơ lần chạy |

## C. Không nhất quán giữa các file

| # | Vấn đề | Bằng chứng | Mức | Đề xuất |
|---|---|---|---|---|
| B-03 | Lý do severity của BUG-06 mâu thuẫn bảng 5.1 | `triage.md` mục 3 ghi "tiền ghi cho sai khách" cho Medium; bảng 5.1: Medium là "sai dữ liệu không liên quan tiền", High gồm "dữ liệu sai về tiền". DB-21: tiền là rủi ro cao nhất | Nhỏ | Giữ Medium thì ghi lý do (5 dòng, một lượt thuê, tổng tiền theo khách bị lệch không đáng kể, bản chụp lịch sử không ghi thêm được), sửa lời "tiền ghi cho sai khách"; hoặc nâng High. Người duyệt quyết (severity đã duyệt giữ nguyên, C-16) |
| B-05 | RTM: tiêu đề không ghi lần chạy; AC-3 gộp ba phần | `rtm.md` phần đầu không có mã lần chạy, commit, engine; chỉ có ở từng dòng. AC-3 gộp (a), (b), (c): "Không đạt" mà không chỉ phần nào (TC-006 là (a), TC-005, 007 là (b), TC-009 là (c)) | Nhỏ | Thêm dòng "Lần chạy: mã, commit, `code_hash` rút gọn, engine" ở đầu; tách AC con (a), (b), (c) hoặc cột "Phần của AC" (nếu cột `linked_ac` ghi được) |

## D. Sai kỹ thuật / sai chuẩn

Không có (xem B-09 cho điểm mong manh).

## E. Đề xuất quy trình

| # | Vấn đề | Bằng chứng | Mức | Đề xuất |
|---|---|---|---|---|
| B-11 | Chưa tự chạy repro | Quy ước phiên soát không kết nối CSDL. Hai lần chạy chỉ có ở `repro-output.txt`, `defects.md` | Nghi ngờ | Orchestrator chạy giúp một lần BUG-01, BUG-02, BUG-03, BUG-04 trên CSDL mới từ template (vai `qa_test`), ra thư mục nháp, so với `repro-output.txt`: mong đợi 2 lượt mở; 23503 ở 2022-04, ghi được ở 2025-11; hai lỗi "no partition"; -5.00 ghi được. Lệch thì hạ kết luận |

## Việc cần làm trước khi sang bước sau (xếp theo mức độ)

1. Lớn: B-01, B-02, B-04.
2. Nhỏ: B-03, B-05 → B-10 (nhóm B-06 → B-09 sửa cùng lúc khi viết lại repro).
3. Nghi ngờ: B-11, chạy xác nhận repro; kết quả đạt thì đóng.
4. Sau khi sửa: sinh lại `rtm.md` bằng script, `check_docs.py` 0 lỗi, soát lượt 2 phần thay đổi.

## Xử lý sau review

| Mã | Xử lý |
|---|---|
| B-01 | Xem mục "Xử lý phát hiện" cuối file |
| B-02 | Xem mục "Xử lý phát hiện" cuối file |
| B-03 | Xem mục "Xử lý phát hiện" cuối file |
| B-04 | Xem mục "Xử lý phát hiện" cuối file |
| B-05 | Xem mục "Xử lý phát hiện" cuối file |
| B-06 | Xem mục "Xử lý phát hiện" cuối file |
| B-07 | Xem mục "Xử lý phát hiện" cuối file |
| B-08 | Xem mục "Xử lý phát hiện" cuối file |
| B-09 | Xem mục "Xử lý phát hiện" cuối file |
| B-10 | Xem mục "Xử lý phát hiện" cuối file |
| B-11 | Xem mục "Xử lý phát hiện" cuối file |

## Xử lý phát hiện (lượt sửa của orchestrator, 2026-12-23)

| Mã | Xử lý |
|---|---|
| B-01 | Thêm khối "Đọc nhanh", ticket, ngày và người báo, cách tái hiện chung, bước đánh số, bằng chứng của từng bug |
| B-02 | Xếp lại priority theo bảng 5.1 kèm lý do: BUG-04 P2, BUG-05 P2 |
| B-03 | BUG-06 lên High (dữ liệu sai về tiền), giữ P3 kèm lý do |
| B-04 | Không sửa `build_rtm.py`: đổi script sau lần chính thức làm đổi `code_hash`, RTM thành "Hết hiệu lực". Ghi lệch ở `defects.md` (Đọc nhanh) và báo cáo mục 4; đưa về kit thành bài học |
| B-05 | Giữ: RTM do script sinh; đầu RTM là khuôn của kit, bài học cho kit |
| B-06 | `repro.sql` của BUG-01, BUG-04 in trạng thái trước |
| B-07 | Thêm số phân vùng, nhánh khách mồ côi, danh sách bản đĩa hai lượt mở vào `repro.sql`; số còn lại dẫn TC và lần chạy |
| B-08 | Mỗi `repro.sql` in phiên bản, CSDL, vai; `VERBOSITY verbose` để có SQLSTATE; chạy lại 2 lần, `repro-output.txt` mới |
| B-09 | BUG-03 kiểm `partdefid` và sắp theo tên phân vùng; câu về SERIALIZABLE của BUG-01 viết lại theo Q17 |
| B-10 | Tiêu đề có tiền tố chức năng; SHA-256 ghi đủ |
| B-11 | Đã chạy lại `repro.sql` của BUG-01 → BUG-07, mỗi bug 2 lần trên CSDL mới: khớp mong đợi của review |
