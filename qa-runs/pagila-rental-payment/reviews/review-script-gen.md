# Review: script-gen, pagila-rental-payment

Biên bản review bước `[3]` viết test, migration và công cụ CI của feature pagila-rental-payment, trước lần chạy chính thức.

- **Ngày · Reviewer**: 2026-12-23 · qa-reviewer
- **Phiên bản soát**: `2d03ad2` cộng thay đổi chưa commit (6 file test, 2 migration, `compare_draft.py`, hai workflow)
- **Kết luận**: Cần sửa (lượt 1; lượt 2 ở cuối file: Đạt có điều kiện). Test bám đúng TC, mọi đối chứng âm đã đỏ, baseline khớp, 8 test đỏ đều do lỗi dữ liệu hay bug đã biết. Còn một điểm Lớn: TC-022 không kiểm trigger và không so danh mục sau khi xuống, nên lỗi trong file `down` lọt qua. Sửa S-01 rồi soát lượt 2 trước khi chạy chính thức.
- **Số phát hiện**: Nghiêm trọng 0, Lớn 1, Nhỏ 10, Nghi ngờ 1
- **Phạm vi · Nguồn đối chiếu**: `tests/test_rental_functions.py`, `test_rental_rules.py`, `test_rental_concurrency.py`, `test_last_updated.py`, `test_payment.py`, `test_due_date_migration.py`; `db/migrations/001_*`, `002_*`; `scripts/compare_draft.py`, `tests/unit/test_compare_draft.py`; `.github/workflows/checks.yml`, `gitleaks.yml`; đối chiếu `test-cases.csv`, `casebook.md`, `data-plan.md`, `reviews/review-test-impl.md`; `tests/conftest.py`, `scripts/lib/sqlguard.py`, `scripts/migrate.py`; `checklist-database-sql.md`, `rules-database-sql.md`, `tooling-database-sql.md` mục 4

## Phạm vi và cách kiểm

- Máy kiểm: `check_sql.py` 0 lỗi, `check_docs.py` 0 lỗi 0 cảnh báo, `pytest tests/unit`: 157 đạt, 1 bỏ qua (gác cần CSDL, không có mật khẩu ở phiên soát).
- Đọc đủ 6 file test và so từng test với dòng TC (25 TC, 28 test sau khi tách tham số của TC-021). Không chạy lại nháp: 3 lần nháp đã có, lần mới nhất bắt đầu sau lần sửa cuối của file test (file test sửa lần cuối trước lúc lần 3 bắt đầu), nên kết quả khớp mã hiện tại.
- Đọc `.json` và `.log` của cả 3 lần nháp; đối chiếu chỗ hỏng của 8 test đỏ với dữ liệu quan sát O-01, O-03, O-04, O-10 và bug dự kiến.
- So hai truy vấn kỳ vọng của hai function trong test với `casebook.md` theo cách chuẩn hoá của `lib/casebook.normalize`: giống nhau từng ký tự sau chuẩn hoá. Truy vấn vi phạm INV-01 → INV-06 do `neg` đọc thẳng từ `casebook.md`, test không chép lại.
- Đọc `migrate.py`: mỗi phiên bản chạy trong một giao dịch riêng, `set local lock_timeout = '5s'`, lỗi thì rollback phiên bản đó.

### Các lần nháp đã đọc

| Lần chạy | Số test | Kết quả | x/N | Baseline | Ghi chú |
|---|---|---|---|---|---|
| `run-20261223T110935Z` | 27 | 19 đạt, 8 đỏ | TC-007 0/20; TC-008 20/20; TC-009 20/20 | `baseline_diff` rỗng | Thiếu một tham số của TC-021 (`ALTER` trên `rental`); đối chứng âm chỉ có bản ghi INV-02 một nhánh |
| `run-20261223T111911Z` | 28 | 19 đạt, 9 đỏ | như trên | rỗng | TC-023 đỏ `UniqueViolation` (trùng chỉ mục duy nhất của dữ liệu test), lỗi script, sửa ở lần sau |
| `run-20261223T112038Z` | 28 | 20 đạt, 8 đỏ | TC-007 0/20; TC-008 20/20; TC-009 20/20 | rỗng; `leftover_disposable` rỗng | Lần mới nhất, hợp lệ (`valid`), mã thoát 1 do 8 test đỏ có chủ đích |

Tám test đỏ của lần mới nhất: TC-005 (lượt mở thứ hai được nhận), TC-006 (2 908 cặp chồng, O-01), TC-007 (0/20, không có ràng buộc), TC-013 (từ 2026-08-01 và `now()` bị từ chối `23514`, không có phân vùng), TC-014 (-0,01 được lưu), TC-015 (ba nhánh ở phân vùng 2026-01 được nhận, O-10), TC-017 (5 dòng, O-04), TC-018 (14 665 dòng, O-03). Mọi chỗ hỏng khớp bug hay lỗi dữ liệu đã nêu ở `test-cases.csv`, `casebook.md`; không có đỏ vì lỗi script.

Đối chứng âm ở lần mới nhất (trước, sau câu phá, sau rollback): INV-01 0/1/0 (TC-006), INV-02 0/1/0 ba lần (TC-016), INV-03 0/1/0, INV-04 0/1/0, INV-05 0/1/0, INV-06 0/1/0. Cả 6 bất biến đã đỏ trên dữ liệu sửa tạm; kết quả trên dữ liệu của lần chạy (INV-01, 03, 04) tách riêng và đỏ đúng dự kiến.

## Checklist

| Mã | Kết quả | Bằng chứng |
|---|---|---|
| CK-DB-04 | Đạt | Mọi kết nối của test đi qua `dbutil.connect` (vai test); `check_role` ở fixture từ chối superuser và `postgres`; migration chạy qua `migrate` do `run_tests.py` thực hiện bằng vai chủ; `run_tests.py` lọc mật khẩu quản trị khỏi môi trường pytest; `check_sql` SQL-2 0 lỗi |
| CK-DB-05 | Đạt | Sáu bất biến đều có `neg`, bản ghi đỏ ở cả 3 lần nháp (trừ lần 1 chưa đủ nhánh INV-02); INV-02 thử ba nhánh; câu phá dùng giá trị ngoài miền (`max + 1000`, -0,01, lùi một ngày); INV-01 thử cả cặp biên nửa mở |
| CK-DB-06 | Đạt có điều kiện | TC-005, 013, 014, 015, 020, 021, 025 đọc lại sau thao tác bị từ chối; thiếu ở TC-023 sau lỗi `23502` (S-06) |
| CK-DB-07 | Đạt có điều kiện | Mức cô lập, thứ tự, `lock_timeout` 5 s, `statement_timeout` 15 s, thời hạn `join` 10 s, N = 20 khớp `data-plan.md` mục 2, x/N qua `repeat`, `assert ok == N`. Điều kiện: S-04, S-05 |
| CK-DB-08 | Không đạt | Lên, xuống, lên lại từng pha có; trước/sau gồm số dòng, băm `rental` bỏ `last_update`, luật `last_update` đúng `data-plan.md` mục 3, code ghi cũ ở TC-023, `lock_timeout` ở TC-025. Thiếu: kiểm trigger và so danh mục (S-01); TC-025 chặn ở câu lệnh đầu (S-02) |
| CK-DB-09 | Đạt | `check_sql` 0 lỗi; mọi SQL tham số `%s`; `limit %s` là tham số; không f-string; câu `TRUNCATE`/`ALTER` của TC-021 là hằng viết sẵn, không ghép |
| CK-DB-17 | Đạt | Fixture `pagila` mở giao dịch ngoài, kiểm trạng thái, vai, `search_path`; teardown kiểm cùng giao dịch; test không `commit` trên `pagila`; `with pagila.transaction()` chỉ là savepoint; `neg` tự kiểm `INTRANS`; commit ở TC-009 và migration nằm trên CSDL dùng một lần |
| CK-DB-12 | Đạt | `disposable` xoá `WITH (FORCE)` ở teardown; `leftover_disposable` rỗng cả 3 lần; `holder` của TC-025 đóng trong `finally` |
| CK-DB-18 | Đạt | `baseline_diff` rỗng cả 3 lần |
| CK-DB-10 | Đạt | Đơn vị đếm khớp `casebook.md`; đếm lượt mở theo bản đĩa, số thanh toán theo bảng cha |
| CK-DB-01 | Đạt có điều kiện | Kỳ vọng của hai function đọc bảng gốc, không gọi function nào của Pagila; TC-004, 010, 023 tính tay. Điều kiện: S-07 |

## Đối chiếu từng TC

Mỗi test làm đúng việc dòng TC nêu, trừ các chỗ nêu ở mục A. Đã kiểm khả năng đỏ:

- TC-001 → 004: bốn phân vùng đầu vào chọn bằng truy vấn trên bảng gốc, không ghim mã; so với oracle ở mọi trạng thái; khẳng định rõ tập rỗng, không rỗng, tham số `NULL`. Đỏ được khi function trả bản đang thuê hay bỏ bản chưa từng thuê (TC-002).
- TC-005: đỏ thật ở lần chạy (bản đĩa 1 có 2 lượt mở), thông báo nêu bản đĩa và số lượt mở.
- TC-006, 016 → 019: câu sửa tạm viết trong test, không lấy từ truy vấn vi phạm; sau `Rollback` của savepoint, `neg` chạy tiếp trên dữ liệu của lần chạy (bước 2 của TC), nên bản ghi đỏ và kết quả dữ liệu tách nhau.
- TC-007 → 009: hai kết nối thật, thứ tự cố định bởi test, TC-009 chờ khoá bằng `pg_stat_activity` (không chờ cố định); `blocked` nằm trong điều kiện đạt.
- TC-010: mỗi luật một dòng riêng, oracle `transaction_timestamp()` đọc trong cùng giao dịch, khẳng định thêm `last_update` trước khác mốc nên không xanh giả khi trigger không chạy.
- TC-012 → 015, 020, 021: mỗi giá trị một savepoint, đọc lại số thanh toán; test gom mọi lệch vào một `assert` nên lần chạy thấy hết.
- TC-022 → 025: dùng `migrate`, vai test chỉ đọc; luật `last_update` đúng `data-plan.md` mục 3.
- Phụ thuộc thứ tự: không; mỗi test tự lấy khoá từ bản sao của lần chạy hoặc từ CSDL dùng một lần riêng.
- TC-009 và TC-020 không có đối tượng đang test trên Pagila (chỉ đỏ khi engine đổi hành vi). Đã ghi ở cột `notes` của `test-cases.csv` sau `review-test-impl.md` M-03; không nêu lại.

## A. Phát hiện mới

| # | Vấn đề | Bằng chứng | Mức | Đề xuất |
|---|---|---|---|---|
| S-01 | TC-022 không kiểm trigger và không so danh mục sau khi xuống. Dòng TC nói "có trigger"; test chỉ đếm function qua `pg_proc`. Trigger có thể mất (hay sai sự kiện) mà test vẫn xanh. Riêng `002_..._contract.down.sql` tạo lại function và trigger bằng mã chép từ 001; sai ở đó (quên `CREATE TRIGGER`, `AFTER` thay `BEFORE`) không test nào bắt: TC-022 sau `002 down` chỉ kiểm cột cho phép rỗng và `fill_function == 1`, TC-023 chỉ chạy tới pha 002 `up`. Xuống tới V0 chỉ kiểm cột và function, nên chỉ mục, ràng buộc hay đối tượng khác sót lại không lộ | `tests/test_due_date_migration.py:20` (`FILL_FUNCTION`), `:31`, `:52`, `:62`, `:70`; `db/migrations/002_rental_due_date_contract.down.sql`; dòng TC-022 ("có trigger", "002 down không đổi dữ liệu"); `lib/dbutil.py` đã có `catalog(conn)` | Lớn | DB-07, CK-DB-08, C-02. Trong `state()` thêm bản ghi trigger của `rental` (tên, `tgtype`, `tgenabled`, từ `pg_trigger` bỏ trigger nội bộ) và `dbutil.catalog` (bỏ `qa_schema_version`). Khẳng định: danh mục V0 = V0b; danh mục sau `002 down` = danh mục sau `001 up`; danh mục sau `up` lại = danh mục sau 002 lần đầu; trigger `rental_fill_due_date` có đúng một dòng ở pha mở rộng, không có ở pha thu hẹp. Thêm một bước TC-023: sau `002 down`, code ghi cũ lại được điền `due_date` (hay ghi chú vì sao không). Nếu vai test không đọc được danh mục, đọc qua fixture hay ghi lý do |
| S-02 | TC-025 chặn migration ở câu lệnh đầu tiên (`ALTER TABLE` cần khoá bảng), nên "không để lại thay đổi" đúng cả khi bộ chạy bỏ giao dịch: chưa có câu nào kịp áp dụng. Test không phát hiện được hồi quy mất tính nguyên tử | `test_due_date_migration.py:135-150`; `scripts/migrate.py` (`with c.transaction()`) | Nhỏ | DB-07. Chặn một câu về sau, vd phiên giữ khoá `ACCESS EXCLUSIVE` trên `public.film` (đọc ở câu backfill) hay `inventory` nếu vai test có quyền, để `ALTER`, trigger, function đã chạy trước khi hết giờ; rồi khẳng định không còn cột, trigger, function. Không có quyền thì ghi giới hạn vào `notes` của TC-025 |
| S-03 | Lý do từ chối không được khẳng định ở ba chỗ. TC-014: dòng TC nói `22003` cho 1000,00 và 999,995, test chỉ yêu cầu "bị từ chối" (`state` chỉ in ra khi lệch). TC-013: bước 1 chỉ cần "từ chối". TC-005: bắt `IntegrityError` chung. Từ chối vì lý do khác (thiếu phân vùng `23514`, khoá ngoại) vẫn xanh | `test_payment.py:74-91` (`stored != want`), `:53-66`; `test_rental_rules.py:39` | Nhỏ | CK-DB-06, C-02. TC-014: thêm điều kiện `state == "22003"` cho hai giá trị vượt kiểu. TC-013 bước 1 và TC-005: ghi `SQLSTATE` chấp nhận được vào `test-cases.csv` (qua HITL #2 thu nhỏ) hay in vào thông báo; không đổi kỳ vọng đã duyệt |
| S-04 | TC-007 không đặt mức cô lập, dựa vào mặc định của CSDL. Nếu mặc định đổi, test chạy ở mức khác dòng TC nêu | `test_rental_concurrency.py:84-85` (`isolation=None`), `:41-48` | Nhỏ | DB-06. Truyền `psycopg.IsolationLevel.ReadCommitted` tường minh |
| S-05 | Lỗi ngoài dự kiến trong một lần lặp làm dừng cả vòng và không ghi x/N. `assert check_ok(...)` trong `check_then_rent` ném `AssertionError` ở lần lặp đầu; `repeat(...)` chỉ chạy sau vòng lặp | `test_rental_concurrency.py:63-64`, `:90`, `:106`, `:163` | Nhỏ | C-49, DB-06. Bắt lỗi từng lần lặp, tính là lần sai kèm lý do, và ghi `repeat` kể cả khi `assert` sau đó đỏ; giữ nguyên "không thử lại" |
| S-06 | TC-023 không đọc lại sau khi pha thu hẹp từ chối lượt thuê không có `due_date` (`23502`) | `test_due_date_migration.py:112-118` | Nhỏ | DB-04, CK-DB-06. Đếm `rental` trước và sau, khẳng định bằng nhau (kết nối đang ở giao dịch rollback nên đủ) |
| S-07 | Truy vấn kỳ vọng của hai function chép vào test (`AVAILABLE`, `OPEN_RENTAL_CUSTOMER`), không có gì khoá chúng với `casebook.md`: sửa một nơi thì lệch ngầm. Ngoài ra ở TC-004 `q.oracle` chỉ dùng để chọn đầu vào nên gác "đã gọi oracle" xanh dù kỳ vọng tính tay | `test_rental_functions.py:13`, `:110`, `:137-138` | Nhỏ | DB-19. Thêm test đơn vị hay gác lúc thu thập so `normalize()` của hai chuỗi với khối `sql` thứ hai trong mục "Truy vấn kỳ vọng độc lập" của `casebook.md`; ghi một dòng ở TC-004 rằng kỳ vọng tính tay, `q.oracle` chỉ chọn đầu vào |
| S-08 | Chữ ký chỗ hỏng của `compare_draft.py` là `file:line: Exception`: không thấy khác biệt bên trong cùng một `assert` (TC-013, 014, 015 gom mọi lệch vào `assert deviations == {}`, TC-017, 018 cùng `sqlguard.py:118`). Một lệch mới ở TC-014 (vd 1,005 lưu sai) vẫn khớp lần chính thức. Chỗ hỏng trong thư viện bên ngoài mang đường dẫn khác giữa máy Windows và runner Linux. Số dòng đổi theo mọi sửa file test | `scripts/compare_draft.py:37-41`, `:70-72` | Nhỏ | C-49. Ghi thêm vào bản ghi chạy một chữ ký nội dung (băm của `deviations`, số dòng vi phạm), hoặc chấp nhận và ghi giới hạn vào `ke-hoach-kiem-thu.md` mục 5.2; chuẩn hoá đường dẫn thư viện về dạng `site-packages/...` |
| S-09 | Test đơn vị của `compare_draft` còn thiếu ca: `main()` (mã thoát 0, 1, 2; không có lần nháp; feature lạ), băm truy vấn đối chứng đổi (khác với mất hẳn), cảnh báo `code_hash` khác | `tests/unit/test_compare_draft.py` (9 ca); `compare_draft.py:79-110` | Nhỏ | Pipeline mục 6.2 (mỗi cách báo đạt sai có ca đỏ). Thêm các ca này, dùng thư mục tạm cho `ROOT` |
| S-10 | Số lần nháp không khớp: `docs/ai-log.md` dòng 3 ghi "4 lần nháp", trên đĩa có 3 bản ghi; báo cáo giao việc cần liệt kê từng lần (script-gen-sql, bước 11) và tối đa 2 lần mỗi TC | `docs/ai-log.md:14`; `test-results/db-draft/pagila-rental-payment/` | Nhỏ | Sửa số, hay ghi lần thứ tư bị huỷ ở đâu và vì sao không có bản ghi |
| S-11 | Mã cứng hai cửa hàng `1`, `2` trong test; hợp ở dữ liệu mẫu nhưng đi ngược nguyên tắc "khoá lấy từ bản sao lúc chạy" của `data-plan.md` mục 1 | `test_rental_functions.py:31-35` (`PAIR_OTHER_STORE_ONLY`, `case when min(i.store_id) = 1`), `test_last_updated.py:66` | Nhỏ | DB-08. Chọn cửa hàng kia bằng `select store_id from public.store where store_id <> %s order by 1 limit 1` |
| S-12 | Hai workflow chưa chạy lần nào; không có bằng chứng bản nháp trên runner Linux khớp bản nháp trên Windows (test đồng thời, `now()`, đường dẫn chỗ hỏng). Gitleaks chưa thử với repo này (khớp quy tắc chung giả có thể bắt chuỗi digest, hash) | `.github/workflows/checks.yml` (bước `draft`), `gitleaks.yml`; `PM-05` ở `reviews/pm/20261223-kickoff.md` | Nghi ngờ | Cách kiểm: lần chạy CI đầu sau khi commit đồng thời test, lần chính thức và `run-results/` (thứ tự đã ghi ở kế hoạch 5.3). Trước đó `checks.yml` đỏ vì chưa có lần chính thức, nên không đọc nhầm là lỗi mới. Đã xem lại cấu hình: cú pháp lệnh, quyền `contents: read`, ghim digest, che mật khẩu trước khi ghi vào môi trường, `bash -e` không làm dừng vòng lặp nhờ `|| code=$?` và `|| rc=1` |

Đếm: Lớn 1 (S-01); Nhỏ 10 (S-02 → S-11); Nghi ngờ 1 (S-12).

## B. Thiếu sót

- Chưa có TC cho `INSERT` có `last_update` NULL và `UPDATE` tự ghi `last_update` kèm đổi cột khác (đã nêu M-10 ở `review-test-impl.md`, spec không đổi): không phải lỗi của bước này.
- `002 up` dùng `SET NOT NULL` quét cả bảng dưới khoá `ACCESS EXCLUSIVE`; với Pagila (16 044 dòng) không đáng kể, nên không nêu thành phát hiện. Ghi vào "Cải tiến trong tương lai" nếu mở rộng sang bảng lớn.

## C. Không nhất quán giữa các file

- `docs/ai-log.md` ghi 4 lần nháp, trên đĩa có 3 (S-10).
- Phần giải thích đầu `compare_draft.py` và `ke-hoach-kiem-thu.md` mục 5.2 nói "cùng chỗ hỏng"; thực tế so `file:line: Exception` (S-08), nên nên ghi rõ mức chi tiết.

## D. Sai kỹ thuật / sai chuẩn

Không có ngoài S-01 → S-09.

## E. Đề xuất quy trình

- Với test migration, đưa so danh mục trước/sau vào khung (`dbutil.catalog` đã có) thay vì mỗi test tự chọn vài chỉ báo; nên thêm bước này vào `docs/qa-kit/tooling-database-sql.md` mục 4 khi gửi ngược về kit.

## Việc cần làm trước khi sang bước sau (xếp theo mức độ)

1. S-01 (Lớn): thêm kiểm trigger và so danh mục ở TC-022, thêm bước code ghi cũ sau `002 down`; chạy nháp lại (tối đa một lần cho TC-022) rồi soát lượt 2.
2. S-02 → S-11 (Nhỏ): sửa cùng đợt nếu rẻ, không chặn lần chạy chính thức; S-03, S-04 nên sửa trước vì đổi mã test (sau lần chính thức `code_hash` khoá).
3. S-12 (Nghi ngờ): kiểm ở lần CI đầu.

## Kết luận về lần chạy chính thức

Chưa được bắt đầu. Luật trước lần chạy chính thức yêu cầu không còn Nghiêm trọng hay Lớn; còn S-01. Các điều kiện khác của luật đã đạt: máy kiểm 0 lỗi, test đơn vị đạt, mọi đối chứng âm đỏ ở lần nháp, baseline sau bằng trước, số test khớp số TC (25 TC, 28 test với tham số), x/N với N = 20 định trước. Sau khi S-01 đóng ở lượt 2 và nhãn ba cổng còn đủ, lần chạy chính thức có thể bắt đầu.

## Xử lý sau review

| Mã | Xử lý |
|---|---|
| S-01 → S-12 | Xem mục "Xử lý phát hiện" cuối file |

## Kiểm lại lượt 2

Soát phần đã sửa theo từng phát hiện lượt 1. Kết luận lượt 2: **Đạt có điều kiện**. Không còn Nghiêm trọng hay Lớn. Số phát hiện còn mở: Nhỏ 3 (S-02 đã ghi giới hạn, S-03 phần còn lại, S-08), Nghi ngờ 1 (S-12).

Cách kiểm: đọc lại `tests/test_due_date_migration.py`, `test_rental_concurrency.py`, `test_rental_functions.py`, `test_payment.py`, `test_last_updated.py`, `tests/unit/test_compare_draft.py`; đọc `CATALOG_SQL` của `scripts/lib/dbutil.py` để biết danh mục gồm những gì; đọc bản ghi `run-20261223T114239Z`; chạy lại `check_sql.py` (0 lỗi), `check_docs.py` (0 lỗi, 0 cảnh báo), `pytest tests/unit` (159 đạt, 1 bỏ qua do không có CSDL ở phiên soát; bên sửa báo 173 đạt với CSDL). Lần nháp mới bắt đầu sau lần sửa cuối của các file test (file test sửa lúc 18:42:24, lần nháp bắt đầu 18:42:39), nên khớp mã hiện tại. Không có file nào bị sửa sau lần nháp.

### Lần nháp mới

| Lần chạy | Số test | Kết quả | x/N | Baseline |
|---|---|---|---|---|
| `run-20261223T114239Z` | 29 | 21 đạt, 8 đỏ (cùng 8 test như lần 3: TC-005, 006, 007, 013, 014, 015, 017, 018) | TC-007 0/20; TC-008 20/20; TC-009 20/20 | `baseline_diff` rỗng; `leftover_disposable` rỗng; hợp lệ |

Đối chứng âm: INV-01, 03, 04, 05, 06 mỗi cái 0/1/0, INV-02 ba lần 0/1/0. Test thứ 29 là test mới `test_oracle_queries_are_the_ones_of_the_casebook` (gắn TC-001, đạt).

### Kiểm từng phát hiện

| # | Kết quả | Bằng chứng |
|---|---|---|
| S-01 | Đã đóng | `state()` có `fill_trigger` (`pg_trigger`, bỏ trigger nội bộ) và `catalog` từ `dbutil.CATALOG_SQL`, bỏ dòng của `qa_schema_version`. Danh mục này gồm cả trigger (kèm băm định nghĩa), function (kèm băm thân), ràng buộc, cột, kiểu, nên lỗi trong file `down` (thiếu trigger, sai sự kiện, sót đối tượng) làm đỏ. Khẳng định: V0 = sau `001 down` (dòng 64) = V0' (dòng 83); sau `002 down` = sau `001 up` (dòng 73); sau `up` lại = sau `002 up` lần đầu (dòng 78, 93); trigger có 1 ở pha mở rộng, 0 ở pha thu hẹp và V0 (dòng 61, 69, 72, 82). TC-023 thêm bước 3: sau `002 down` code ghi cũ lại được điền `due_date` (dòng 135-138). Lần nháp: TC-022, TC-023 đạt |
| S-02 | Đóng ở mức ghi giới hạn | Chú thích đầu TC-025 (dòng 156-157) nói rõ test chứng minh dừng và trạng thái sạch, không chứng minh rollback câu đã chạy; `migrate.py` chạy mỗi phiên bản trong một giao dịch. Chấp nhận, mức Nhỏ còn lại |
| S-03 | Đóng một phần | TC-014 bắt buộc `22003` cho 1000,00 và 999,995 (`test_payment.py:83-88`). TC-013 bước 1 và TC-005 vẫn nhận mọi lỗi từ chối; đề xuất đã nêu là tuỳ chọn, mức Nhỏ còn lại |
| S-04 | Đã đóng | `IsolationLevel.READ_COMMITTED` truyền tường minh ở TC-007 |
| S-05 | Đã đóng | Lỗi ngoài dự kiến trong một lần lặp (`psycopg.Error`, `AssertionError`) tính là lần sai; `repeat` luôn được gọi trước `assert`; TC-009 chưa đổi nhưng đã tự đếm theo từng lần |
| S-06 | Đã đóng | `test_due_date_migration.py:128-132`: đếm `rental` trước và sau lỗi `23502` |
| S-07 | Đã đóng | Test mới so hai truy vấn kỳ vọng với khối `sql` của `casebook.md` sau chuẩn hoá khoảng trắng; đỏ được nếu hai nơi lệch. Chú thích ở TC-004 nói `q.oracle` chỉ chọn đầu vào |
| S-08 | Còn mở, Nhỏ | `compare_draft.py` không đổi: chữ ký vẫn là `file:line: Exception`, không thấy lệch nội dung bên trong cùng một `assert`. Bên sửa coi là giới hạn có chủ đích; chưa thấy ghi ở `docs/ke-hoach-kiem-thu.md`. Đề xuất giữ: ghi giới hạn vào kế hoạch mục 5.2 |
| S-09 | Đã đóng | Thêm `test_a_changed_negative_control_query_is_refused` và `test_main_exit_codes` (mã 2 ba trường hợp, 0, 1). Chưa có ca cảnh báo `code_hash` khác (chỉ in, không đổi mã thoát; chấp nhận) |
| S-10 | Đã đóng | `docs/ai-log.md` dòng 3 ghi "3 lần nháp trước review bước 3"; trên đĩa có 3 bản ghi trước review cộng 1 lần của lượt sửa |
| S-11 | Đã đóng | `PAIR_OTHER_STORE_ONLY` và TC-011 chọn cửa hàng khác từ bảng `store` |
| S-12 | Còn mở, Nghi ngờ | Hai workflow chưa chạy; kiểm ở lần CI đầu (không đổi) |

Không phát hiện mới do phần sửa gây ra: test thứ 29 gắn TC-001 nên số test theo TC vẫn khớp (25 TC, 29 test với 4 tham số TC-021 và một test khoá truy vấn).

### Kết luận về lần chạy chính thức

Được phép bắt đầu, với điều kiện các điều kiện khác của luật vẫn đủ lúc chạy: ba nhãn cổng `Chốt HITL #0, #1, #2` còn nguyên, file quyết định lần chạy đã commit, mọi thay đổi của `tests/`, `scripts/`, `db/` đã commit (`run_tests.py --official` tự kiểm). Máy kiểm 0 lỗi, test đơn vị đạt, mọi đối chứng âm đỏ ở lần nháp, baseline sau bằng trước. Ba mục Nhỏ còn lại (S-02, S-03, S-08) không chặn; sửa chúng sau lần chính thức sẽ đổi `code_hash` và buộc chạy lại, nên nếu muốn sửa thì sửa trước khi chạy.

## Xử lý phát hiện (lượt sửa của orchestrator, 2026-12-23)

| Mã | Xử lý |
|---|---|
| S-01 | TC-022 kiểm `pg_trigger` và so dấu vân tay danh mục ở V0 / V0', sau 001 lên / sau 002 xuống, sau 002 lên / lên cuối; TC-023 thêm code ghi cũ sau 002 xuống. Lượt 2: đóng |
| S-02 | Ghi giới hạn trong TC-025 |
| S-03 | TC-014 đòi 22003 cho 1000,00 và 999,995; TC-013, TC-005 giữ "mọi lần từ chối" theo AC (AC không định mã lỗi), mã lỗi in ở thông báo |
| S-04 | TC-007 đặt READ COMMITTED tường minh |
| S-05 | Lỗi lạ tính là một lần hỏng, x/N luôn ghi |
| S-06 | TC-023 đọc lại số dòng sau 23502 |
| S-07 | Thêm test so hai truy vấn kỳ vọng với `casebook.md` (TC-001); ghi chú TC-004 |
| S-08 | Ghi giới hạn ở kế hoạch mục 5.3 |
| S-09 | Test đơn vị cho mã thoát của `main()` và hash đối chứng âm đổi |
| S-10 | Sửa số lần nháp ở `docs/ai-log.md` |
| S-11 | Cửa hàng kia lấy từ bảng `store` |
| S-12 | Kiểm ở lần CI đầu |
