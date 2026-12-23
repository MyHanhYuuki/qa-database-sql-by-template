# Quy tắc riêng kiểm thử cơ sở dữ liệu SQL (rules-database-sql)

Quy tắc riêng của kiểm thử cơ sở dữ liệu quan hệ bằng SQL, pytest và psycopg trên PostgreSQL chạy cục bộ, mỗi quy tắc một mã `DB-nn`; đọc sau `rules-core.md`.

- **Áp dụng cho**: orchestrator, agent của topic `database-sql`, người làm cùng
- **Mã**: `DB-01` → `DB-21`
- **Hiệu lực**: Bắt buộc hoặc Khuyến nghị (cách đọc ở [rules-core.md](rules-core.md) mục 1)
- **Topic nền**: không có; topic tự đủ
- **Khi trái quy tắc core**: quy tắc này thắng, lý do ghi trong khối

## 1. Cách đọc

- Khối `### DB-nn. <tên>` có 5 nhãn như quy tắc core: **Quy tắc**, **Vì sao**, **Kiểm bằng**, **Hiệu lực**, **Nguồn** ([rules-core.md](rules-core.md) mục 1).
- Mã nguồn P, L, O, K ở [sources-core.md](sources-core.md) mục 1; trang chính thức của nguồn O (tài liệu PostgreSQL 18, psycopg 3, pytest, Pagila, Chinook) và ngày đọc ở [sources-core.md](sources-core.md) mục 2.13. "K lần thử môi trường" là lần thử của topic ngày 2026-12-23 trên PostgreSQL 18.7 cục bộ.
- Topic không có topic nền: mã `PW-nn`, `LPW-nn`, `CK-API-nn` ở dòng **Nguồn** là mã gốc của topic `web-api-playwright` (không copy sang đồ án này); phần cần dùng đã viết lại trong khối.
- Không lặp quy tắc core: chỗ đã có (C-02 test phải fail được, C-04 đối chiếu số test, C-09 oracle từ yêu cầu, C-47 đích được phép, C-49 kết quả không tất định) thì khối ở đây trỏ mã và chỉ thêm phần riêng của cơ sở dữ liệu.
- Mã theo luật số ở [doc-standard-core.md](doc-standard-core.md) mục 9; DB-01 → DB-13 giữ số của đề xuất trong hướng dẫn QA v0.2, DB-14 trở đi là mã mới; khối đặt theo chủ đề nên số không liền.
- Lệnh, tên file của code mẫu (`python scripts/run_tests.py`, `scripts/check_sql.py`, `qa-runs/<feature>/casebook.md`) theo [tooling-database-sql.md](tooling-database-sql.md) mục 4, 5; cách một lần chạy có thể báo đạt sai và máy bắt từng cách: [pipeline-database-sql.md](pipeline-database-sql.md) mục 6.2.

## 2. Đích, vai và dữ liệu mẫu

### DB-14. Chỉ kết nối cơ sở dữ liệu trong danh sách đích; lệnh ghi, phá huỷ chỉ trên CSDL dựng lại được
- **Quy tắc**:
  - Mọi kết nối (test, nạp bản chụp, migration, truy vấn khám phá) chỉ tới `host:cổng` có trong `qa-targets.json`; host ngoài danh sách thì script từ chối, không hỏi lại, không đổi danh sách.
  - Câu lệnh ghi, xoá, `DROP`, `TRUNCATE`, migration chỉ chạy trên CSDL dựng lại được từ bản chụp của đồ án (template và bản sao dùng một lần), không bao giờ trên CSDL thật hay dùng chung của tổ chức.
  - Cổng của PostgreSQL trong `docker-compose.yml` chỉ mở trên `127.0.0.1`.
- **Vì sao**: lỗi của test trên CSDL không đặt lại được là mất dữ liệu thật; kết nối nhầm host là tác động hệ thống không được phép (C-47).
- **Kiểm bằng**: máy: script của code mẫu kiểm host kết nối với `qa-targets.json` trước khi kết nối; đường `docker exec` của lần nạp gọi `docker --context` đã định và kiểm container chạy digest ghim, mở 5432 ở đúng `host:cổng` của đích ([tooling-database-sql.md](tooling-database-sql.md) mục 3, 4); qa-reviewer CK-DB-14.
- **Hiệu lực**: Bắt buộc
- **Nguồn**: C-47, C-45; hướng dẫn QA v0.2 mục 5.9

### DB-01. Engine và phiên bản giống đích; ghi engine, phiên bản, bản chụp vào mỗi lần chạy
- **Quy tắc**:
  - Test về mức cô lập, khoá, migration chạy trên đúng engine và phiên bản đích (container ghim digest); kết quả trên engine khác (vd SQLite trong bộ nhớ) chỉ là thử logic, ghi rõ, không kết luận về đích.
  - Mỗi lần chạy chính thức ghi digest ảnh, phiên bản PostgreSQL, SHA-256 của bản chụp, phiên bản schema (bảng phiên bản của migration).
  - Phiên bản đang dùng ghi kèm lý do chọn: code mẫu ghim PostgreSQL 18.7 vì Pagila cần bản ≥ 18; bản 19 ra 2026-11-19, bản 18 còn hỗ trợ tới 2030-11-14.
- **Vì sao**: hành vi cô lập khác nhau theo engine (PostgreSQL nhận Read Uncommitted nhưng chạy như Read Committed); kết quả không gắn phiên bản thì không tái hiện được (C-05, C-08).
- **Kiểm bằng**: máy: `run_tests.py --official` ghi các trường vào `run-results/run-<UTC>.json`; qa-reviewer CK-DB-03.
- **Hiệu lực**: Khuyến nghị
- **Nguồn**: O PostgreSQL 18 mục 13.2, chính sách phiên bản; C-05, C-08; hướng dẫn QA v0.2 DB-01 (URL đổi sang `/docs/18/`)

### DB-02. Vai test không superuser, quyền tối thiểu; nạp và migration bằng vai chủ
- **Quy tắc**:
  - Ba việc, hai vai: nạp bản chụp và migration bằng vai chủ đối tượng (`postgres` với Pagila); test, sao CSDL từ template bằng vai test (`qa_test`: `LOGIN`, `CREATEDB`, không superuser).
  - Vai test chỉ có quyền đã cấp sau khi nạp (`USAGE` schema, `SELECT/INSERT/UPDATE/DELETE` bảng, `USAGE` sequence, `EXECUTE` function); không `TRUNCATE`, không sửa cấu trúc bảng của dữ liệu mẫu.
  - "Không superuser" không có nghĩa là không tạo được gì: vai test là chủ bản sao nên tạo được schema riêng, extension trusted; phạm vi được phép ghi ở phiếu setup-env.
  - Function `SECURITY DEFINER` chạy với quyền chủ dù vai test gọi; test quyền ghi rõ điều này.
  - Tiến trình chạy test không giữ mật khẩu vai chủ: test cần migration nhờ script chạy lần chạy làm thay (fixture `migrate`).
- **Vì sao**: superuser bỏ qua mọi kiểm tra quyền, nên lỗi quyền của hệ thống và lỗi của test đều bị che; tài liệu PostgreSQL khuyên làm việc bằng vai không superuser.
- **Kiểm bằng**: máy: `check_sql.py` SQL-2 báo test mở kết nối superuser; `run_tests.py` bỏ mật khẩu quản trị khỏi môi trường của pytest; qa-reviewer CK-DB-04.
- **Hiệu lực**: Khuyến nghị
- **Nguồn**: O PostgreSQL 18 mục 21.2 (thuộc tính vai), 5.8 (quyền); C-45; K lần thử môi trường (vai, quyền, `SECURITY DEFINER`); hướng dẫn QA v0.2 DB-02 (sửa: tài khoản chỉ đọc thay bằng vai không superuser trên bản sao)

### DB-12. Chỉ dữ liệu giả; bằng chứng chỉ vài dòng, che trường nhạy cảm
- **Quy tắc**:
  - Chỉ nạp CSDL mẫu có dữ liệu giả hay dữ liệu sinh; không nạp bản sao dữ liệu thật hay bản sao production chưa che.
  - Bằng chứng (bug report, `triage.md`, kết quả truy vấn) chỉ các dòng đủ chứng minh; che email, số điện thoại, địa chỉ. Dữ liệu mẫu có tên giả nhưng email dùng tên miền thật (Chinook) hay email sinh tự động (Pagila), nên máy quét riêng tư vẫn có thể báo.
  - File tải về không commit (thư mục tải về nằm trong `.gitignore`); máy quét bỏ qua thư mục đó có lý do ghi ở tooling.
- **Vì sao**: kết quả truy vấn là nơi thông tin cá nhân lọt dễ nhất (C-39, C-41).
- **Kiểm bằng**: máy quét riêng tư, máy quét bí mật trước commit; qa-reviewer CK-DB-13.
- **Hiệu lực**: Bắt buộc cho phần riêng tư (C-39, C-41); Khuyến nghị cho phần còn lại
- **Nguồn**: P C-39, C-41; O README của Chinook (tên giả), `pagila-data.sql` (email sinh); hướng dẫn QA v0.2 DB-12

### DB-13. Bản chụp tải theo URL ghim kèm SHA-256, ghi giấy phép; không đóng gói
- **Quy tắc**:
  - Mỗi bản chụp `DS-xx` ghi ở `db/snapshots.json`: URL ghim theo tag hay commit, SHA-256, các dòng bị bỏ khi nạp; phiếu setup-env ghi tên, phiên bản, giấy phép.
  - Dữ liệu mẫu không đóng gói vào kit hay đồ án: script tải về theo URL ghim, kiểm SHA-256 trước khi dùng.
  - Pagila dùng từ bản `pagila-v4.1.2` (PostgreSQL License; bản trước có file giấy phép mâu thuẫn với README); Chinook bản `v1.4.5` (MIT). Ghi nguồn gốc Sakila cạnh Pagila; không chép mô tả hay sơ đồ từ trang tài liệu Sakila (tài liệu không theo giấy phép mở).
- **Vì sao**: repo công khai chứa dữ liệu của bên khác phải theo giấy phép; ghim URL và checksum thì mọi lần nạp ra cùng dữ liệu.
- **Kiểm bằng**: máy: `load_snapshot.py` dừng khi SHA-256 khác (test đơn vị có ca checksum sai); qa-reviewer CK-DB-13.
- **Hiệu lực**: Khuyến nghị
- **Nguồn**: O `LICENSE.txt` và README của Pagila tại `pagila-v4.1.2`, `LICENSE.md` của Chinook, trang giấy phép Sakila; quyết định chủ kit 4, 27; hướng dẫn QA v0.2 DB-13 (sửa: căn cứ là giấy phép của Pagila, Sakila chỉ là nguồn gốc)

### DB-15. Nạp bản chụp có kiểm: checksum, dừng ở lỗi đầu, baseline, template khoá kết nối
- **Quy tắc**:
  - Nạp bằng `psql -v ON_ERROR_STOP=1` và kiểm mã thoát; script tự tạo CSDL đích và bỏ các dòng tự xoá, tạo lại CSDL của file gốc (Chinook: `DROP DATABASE`, `CREATE DATABASE`, `\c`).
  - Sau nạp: chạy file chuẩn bị `db/prep_<dataset>.sql` (gỡ quyền tạo bảng của `PUBLIC` trên schema `public`, làm mới materialized view tạo không dữ liệu, cấp quyền cho vai test), ghi baseline số dòng mỗi bảng, rồi đặt `IS_TEMPLATE true` và `ALLOW_CONNECTIONS false`.
  - Muốn sửa template thì bật lại kết nối, sửa, nạp lại baseline, khoá lại; không sửa template trong lúc test chạy.
- **Vì sao**: không có `ON_ERROR_STOP`, psql chạy tiếp qua lỗi nên lần nạp thiếu bảng vẫn "xong" (LDB-02); còn kết nối nào tới template thì lệnh sao CSDL lỗi sau vài giây; template mang dấu của lần trước thì mọi lần chạy sau đo trên dữ liệu bẩn.
- **Kiểm bằng**: máy: `load_snapshot.py` kiểm mã thoát, SHA-256; `run_tests.py` so baseline của CSDL mới với baseline ghi lúc nạp; qa-reviewer CK-DB-15.
- **Hiệu lực**: Khuyến nghị
- **Nguồn**: O PostgreSQL 18 mục 22.3 (template database), trang `CREATE DATABASE`; K lần thử môi trường; LDB-02

## 3. Dữ liệu test và dọn dẹp

### DB-18. Kế hoạch dữ liệu ba lớp; mỗi test case ghi lớp và cách dọn
- **Quy tắc**:
  - `data-plan.md` của feature chia dữ liệu theo ba lớp, cũng là ba giá trị của cột `data_layer`: `snapshot` (bản sao của lần chạy, test chỉ đọc), `transaction` (dòng test thêm, sửa trong giao dịch ngoài, rollback cuối test), `disposable` (CSDL dùng một lần cho test cần commit: đồng thời, migration; xoá cuối test).
  - Dữ liệu chung cho nhiều test cần commit tạo trong CSDL dùng một lần của các test đó, thuộc lớp `disposable`; không tạo dữ liệu chung trên bản sao của lần chạy.
  - Mỗi dòng `test-cases.csv` ghi `data_layer`; `transaction` là mặc định.
  - Test phá huỷ (xoá hàng loạt, `DROP`, đổi cấu trúc) ghi người duyệt ở `data-plan.md`, chỉ chạy trên CSDL dùng một lần.
- **Vì sao**: không chỉ ra lớp thì test ghi vào dữ liệu tham chiếu, các test sau đọc dữ liệu đã đổi; kế hoạch dữ liệu là chỗ người duyệt thấy test nào cần commit.
- **Kiểm bằng**: máy: `check_docs.py` kiểm cột `data_layer`, nhãn `Chốt HITL #2` ở `data-plan.md`; qa-reviewer CK-DB-16.
- **Hiệu lực**: Khuyến nghị
- **Nguồn**: K (ý của kit); hướng dẫn PM v0.2 mục 2.3 (e), (f)

### DB-16. Fixture giao dịch mở giao dịch ngoài và rollback; test cần commit dùng CSDL dùng một lần
- **Quy tắc**:
  - Fixture phạm vi `function` mở kết nối vai test với autocommit tắt, chạy một lệnh để mở giao dịch ngoài, kiểm trạng thái kết nối đang trong giao dịch, rồi mới đưa cho test; cuối test `rollback()`.
  - Trong test, `with conn.transaction()` chỉ là savepoint vì giao dịch ngoài đã mở; test không tự `commit()`.
  - Test cần commit thật (hai kết nối đồng thời, migration, `CREATE DATABASE`) chạy trên CSDL dùng một lần sao từ template, xoá sau khi xong; lệnh `CREATE DATABASE`, `DROP DATABASE` đi qua kết nối autocommit.
- **Vì sao**: psycopg mở giao dịch thật khi chưa có giao dịch ngoài và commit lúc ra khối `transaction()`, nên test tưởng được rollback mà đã ghi vào CSDL (LDB-01); `CREATE DATABASE` không chạy trong khối giao dịch.
- **Kiểm bằng**: máy: fixture của `tests/conftest.py` dừng khi kết nối không ở trong giao dịch; test đơn vị có ca đỏ cho fixture thiếu giao dịch ngoài; kiểm "không để lại dấu" (DB-17) bắt phần còn lọt; qa-reviewer CK-DB-17.
- **Hiệu lực**: Khuyến nghị
- **Nguồn**: O psycopg 3 "Transactions management", pytest "How to use fixtures", PostgreSQL 18 trang `CREATE DATABASE`; K lần thử môi trường; LDB-01

### DB-17. Không để lại dấu: baseline số dòng sau lần chạy bằng trước
- **Quy tắc**:
  - Lần chạy chính thức ghi baseline số dòng mỗi bảng (bảng gốc, không đếm phân vùng riêng) trước và sau; lệch thì lần chạy không hợp lệ, không chấm test nào của lần đó.
  - Baseline so số dòng và mã băm nội dung của mọi bảng trong mọi schema người dùng (sửa nội dung giữ nguyên số dòng vẫn bị bắt), cùng dấu vân tay danh mục đối tượng (schema, function, view, sequence, trigger, chủ sở hữu); không so giá trị sequence: sequence không quay lui khi rollback.
  - Cột đổi theo trigger (vd `last_update` của Pagila sau backfill) có luật rõ ở `data-plan.md`: so cả cột hay loại cột kèm lý do; không loại âm thầm.
  - Lệch baseline là `script-issue` (dọn sai, rollback lọt) cho tới khi chứng minh do hệ thống ghi thừa (trigger, function).
- **Vì sao**: dữ liệu rò giữa test làm kết quả phụ thuộc thứ tự; một lần rò không ai thấy làm mọi lần sau đo trên dữ liệu khác bản chụp.
- **Kiểm bằng**: máy: `run_tests.py` ghi baseline trước / sau theo bảng vào `run-<UTC>.json`, lệch thì đánh dấu lần chạy không hợp lệ và thoát khác 0; test đơn vị có ca đỏ; qa-reviewer CK-DB-18.
- **Hiệu lực**: Khuyến nghị
- **Nguồn**: O PostgreSQL 18 mục 13.2 (sequence không rollback); K lần thử môi trường; P PW-23 (ý: chỉ đụng dữ liệu của mình)

### DB-11. Dọn theo id đã tạo, theo thứ tự khoá ngoại, báo dòng sót
- **Quy tắc**:
  - Dữ liệu một test commit vào CSDL mà lần chạy còn đếm baseline (khi không dùng được CSDL dùng một lần của lớp `disposable`, DB-18): dọn chỉ các id test đã tạo, con trước cha, trong teardown, trước khi đếm baseline sau; dọn lỗi thì báo danh sách id sót.
  - Cuối đợt dòng sót 0; CSDL dùng một lần đã xoá; template không đổi.
  - Không xoá rộng theo mẫu tên.
- **Vì sao**: xoá rộng có thể trúng dữ liệu không phải của test; dọn sót làm baseline lệch ở lần sau.
- **Kiểm bằng**: máy: baseline sau = trước (DB-17); qa-reviewer CK-DB-12.
- **Hiệu lực**: Bắt buộc cho dọn theo id (P PW-23); Khuyến nghị cho phần còn lại
- **Nguồn**: P PW-23, PW-34; hướng dẫn QA v0.2 DB-11

## 4. Oracle

### DB-03. Bất biến có nguồn; truy vấn vi phạm có đối chứng âm đã đỏ
- **Quy tắc**:
  - Mỗi bất biến `INV-nn` ở `casebook.md` có: câu kiểm được, nguồn đã duyệt (requirement, câu trả lời `Qn`, quy ước được duyệt ở HITL #1), một truy vấn vi phạm trả **chỉ các dòng sai** (khối `sql` của mục, không tham số); 0 dòng là đạt.
  - Mỗi truy vấn vi phạm có đối chứng âm: trong giao dịch của test, cố ý tạo một dòng vi phạm, thấy truy vấn trả đúng dòng đó, rồi rollback. Truy vấn chưa từng trả dòng trên đối chứng âm là oracle chưa chứng minh.
  - Test kiểm bất biến và đối chứng âm bằng một lời gọi `neg(conn, "INV-nn", câu phá, tham số)`: fixture chạy đúng truy vấn của `casebook.md` trước, trong và sau lần phá; test không tự viết lại truy vấn, không tự ghi kết quả đối chứng.
  - Dữ liệu gốc đã đạt bất biến thì đối chứng âm phải thử cả miền mà dữ liệu gốc không có (vd Chinook: mọi `quantity` = 1 nên đối chứng thử `quantity` > 1).
  - Bất biến suy từ dữ liệu hiện có là quan sát, không phải oracle (C-09); số bất thường đếm được trên dữ liệu mẫu thành câu hỏi ở bước 1.
- **Vì sao**: truy vấn join sai luôn trả 0 dòng là xanh giả (C-02, C-11; LPW-08).
- **Kiểm bằng**: máy: `check_sql.py` SQL-3, SQL-7; fixture `neg`; `build_rtm.py` đòi bản ghi của `neg` cho mỗi mã ở cột `invariant` của CSV, SHA-256 khớp `casebook.md`; qa-reviewer CK-DB-01, CK-DB-05.
- **Hiệu lực**: Bắt buộc cho đối chứng âm (C-02, C-11); Khuyến nghị cho dạng truy vấn
- **Nguồn**: P C-02, C-11, LPW-08; K lần thử môi trường (bất biến tổng hoá đơn 412 / 412 trên Chinook, `quantity` luôn 1); hướng dẫn QA v0.2 DB-03

### DB-19. Oracle độc lập với đối tượng đang test
- **Quy tắc**:
  - Kỳ vọng của test tính độc lập: số tính tay từ dữ liệu nhỏ do test tạo, hay truy vấn thứ hai do test-impl viết theo requirement; không gọi chính function, view, câu SQL đang test để tính kỳ vọng.
  - Truy vấn thứ hai đi đường khác (bảng gốc thay vì view, đếm thay vì hàm) và ghi ở `casebook.md` cạnh bất biến.
- **Vì sao**: oracle dùng lại câu SQL đang test thì sai của câu đó xuất hiện ở cả hai phía, test luôn xanh; oracle phải lấy từ yêu cầu, không từ hành vi hiện tại (C-09).
- **Kiểm bằng**: máy: `check_sql.py` báo oracle gọi chính đối tượng được test; qa-reviewer CK-DB-01.
- **Hiệu lực**: Bắt buộc cho "oracle không lấy từ hành vi hiện tại" (C-09); Khuyến nghị cho máy kiểm
- **Nguồn**: P C-09, C-11; hướng dẫn PM v0.2 mục 2.3 (e) mục 3 của rules

### DB-04. Thao tác bị từ chối thì kiểm không có ghi một phần ở mọi bảng
- **Quy tắc**: Sau mọi thao tác trả lỗi (vi phạm ràng buộc, giao dịch hỏng, function báo lỗi), đọc lại mọi bảng liên quan và so với mốc trước thao tác; không chỉ kiểm có ngoại lệ.
- **Vì sao**: đồ án P có 3 bug "báo lỗi mà vẫn tạo / sửa" ở API; ngoại lệ không chứng minh rollback.
- **Kiểm bằng**: qa-reviewer CK-DB-06.
- **Hiệu lực**: Bắt buộc
- **Nguồn**: P CK-API-02, PW-16; hướng dẫn QA v0.2 DB-04

### DB-05. Test giao dịch nhiều bước có nhánh lỗi giữa chừng
- **Quy tắc**: Test giao dịch nhiều bước có ca lỗi ở bước giữa (dòng thứ hai vi phạm ràng buộc); oracle liệt kê từng bảng và giá trị mong đợi sau rollback (số dòng, tồn kho, tiền).
- **Vì sao**: chỉ thấy ngoại lệ mà không đọc lại thì giao dịch có thể đã lưu một phần.
- **Kiểm bằng**: qa-reviewer CK-DB-06.
- **Hiệu lực**: Khuyến nghị
- **Nguồn**: K (ý của kit); hướng dẫn QA v0.2 DB-05

### DB-09. Đơn vị đếm định nghĩa trước; đếm theo khoá phân biệt
- **Quy tắc**:
  - Mỗi số liệu ghi đơn vị (dòng, khoá nghiệp vụ, lần chạy); join nhiều bảng thì đếm `COUNT(DISTINCT <khoá>)`; bản ghi thử lại của cùng đơn vị không cộng thành đơn vị mới.
  - `LEFT JOIN` khi cần thấy dòng cha không có con; `INNER JOIN` bỏ âm thầm dòng đó, ghi lý do khi dùng.
- **Vì sao**: join một-nhiều nhân dòng, số đếm lớn hơn thật mà không báo lỗi; số liệu tổng hợp phải tự đếm lại được (C-14).
- **Kiểm bằng**: qa-reviewer đếm lại (C-14); CK-DB-10.
- **Hiệu lực**: Khuyến nghị
- **Nguồn**: P C-14; K (ý của kit); hướng dẫn QA v0.2 DB-09 (bỏ nguồn của đồ án chưa đăng ký ở [sources-core.md](sources-core.md) mục 1)

### DB-10. Cột chữ: độ dài, so sánh, hoa thường, dạng chuẩn hoá là một phần của yêu cầu
- **Quy tắc**: Cột chữ có dữ liệu tiếng Việt: test giới hạn độ dài và so sánh với chữ có dấu và không dấu, hoa thường, hai dạng chuẩn hoá Unicode (NFC, NFD); mong đợi theo đối chiếu chữ (collation) và quy ước chuẩn hoá đã duyệt; chưa có quy ước thì là câu hỏi.
- **Vì sao**: độ dài tính theo điểm mã khác nhau giữa hai dạng chuẩn hoá của cùng một chuỗi; so sánh phụ thuộc collation.
- **Kiểm bằng**: qa-reviewer CK-DB-11.
- **Hiệu lực**: Khuyến nghị
- **Nguồn**: K (ý của kit); hướng dẫn QA v0.2 DB-10 (bỏ nguồn của đồ án chưa đăng ký)

## 5. Đồng thời và migration

### DB-06. Test đồng thời ghi mức cô lập, thứ tự thao tác, timeout; báo x/N
- **Quy tắc**:
  - Mỗi test đồng thời dùng hai kết nối thật, ghi mức cô lập, engine, thứ tự thao tác của từng phiên (bảng bước), mong đợi theo bảng hiện tượng của engine.
  - Lỗi tuần tự hoá `40001` (Repeatable Read, Serializable) và deadlock `40P01` có mong đợi rõ: hệ thống chạy lại cả giao dịch hay báo người dùng; nuốt lỗi là bug.
  - Mỗi phiên đặt `lock_timeout` hay `statement_timeout`: không có deadlock thì phiên chờ khoá chờ vô hạn.
  - Chạy N lần định trước, báo x/N (C-49); không gắn nhãn `flaky` mặc định.
- **Vì sao**: tài liệu PostgreSQL yêu cầu ứng dụng sẵn sàng chạy lại cả giao dịch khi lỗi tuần tự hoá; lần thử môi trường thấy lost update 20 / 20 ở Read Committed, write skew phá bất biến ở Repeatable Read, `55P03` khi hết `lock_timeout`.
- **Kiểm bằng**: máy: `run-<UTC>.json` có x/N của test đồng thời; `build_rtm.py` cộng x/N và giữ mọi lần chính thức của cùng `code_hash`, lần hỏng không bị lần chạy lại che; qa-reviewer CK-DB-07.
- **Hiệu lực**: Khuyến nghị
- **Nguồn**: O PostgreSQL 18 mục 13.2, 13.3.4, 13.5, phụ lục mã lỗi; O psycopg 3 trang lỗi (`SerializationFailure`, `DeadlockDetected`); C-49; K lần thử môi trường; hướng dẫn QA v0.2 DB-06 (thêm `40P01`, timeout)

### DB-07. Migration lên, xuống, lên lại; kiểm trước / sau bằng tổng và băm
- **Quy tắc**:
  - Mỗi migration `NNN_<tên>.up.sql` có `.down.sql`; test chạy lên, xuống, lên lại trên CSDL dùng một lần từ bản chụp đại diện, bằng vai chủ đối tượng.
  - Trước và sau: phiên bản schema, số dòng, tổng và băm theo nhóm của cột quan trọng; đếm giống nhau chưa chứng minh dữ liệu giữ đúng.
  - Sau bước lên: kiểu, nullability, mặc định, chỉ mục, khoá ngoại đúng; dòng cũ đọc được; ghi của code cũ vẫn chạy trong giai đoạn mở rộng. Thay đổi phá huỷ (xoá, đổi tên cột) tách theo mở rộng rồi thu hẹp.
  - Mỗi bước có `lock_timeout` và thời hạn; quá hạn thì dừng, khôi phục.
  - Bước xuống không trả lại cột do trigger đổi (vd `last_update` khi backfill bằng `UPDATE`): ghi rõ ở `data-plan.md` và test so cả hai cách (có và không có cột đó).
- **Vì sao**: "lệnh migration thoát 0" không chứng minh dữ liệu giữ đúng; lần thử môi trường thấy backfill đổi `last_update` của 51 805 dòng và bước xuống không khôi phục.
- **Kiểm bằng**: máy: test migration mẫu (`tests/test_migration_example.py`), `scripts/migrate.py` ghi bảng phiên bản; qa-reviewer CK-DB-08.
- **Hiệu lực**: Khuyến nghị
- **Nguồn**: O PostgreSQL 18 mục 13.3 (khoá); K lần thử môi trường; hướng dẫn QA v0.2 DB-07, mục 5.2.4

## 6. Code test

### DB-08. Truy vấn của test luôn tham số hoá
- **Quy tắc**: Giá trị đi vào truy vấn bằng chỗ giữ chỗ `%s` / `%(tên)s` của psycopg, không ghép chuỗi bằng `%`, `+` hay f-string; tên bảng, cột động dùng `psycopg.sql.Identifier`; lọc theo id hay mã lần chạy để giới hạn dữ liệu đọc.
- **Vì sao**: tài liệu psycopg cảnh báo ghép chuỗi là lỗ tiêm SQL; ghép chuỗi trong code test còn dễ đọc nhầm dữ liệu của test khác.
- **Kiểm bằng**: máy: `check_sql.py` báo SQL ghép chuỗi từ dữ liệu; qa-reviewer CK-DB-09.
- **Hiệu lực**: Khuyến nghị
- **Nguồn**: O psycopg 3 "Passing parameters to SQL queries"; hướng dẫn QA v0.2 DB-08 (nguồn O thay "ý của kit")

## 7. Lần chạy chính thức và bug

### DB-20. Lần chạy chính thức do script kiểm cổng, dựng CSDL mới, ghi hồ sơ
- **Quy tắc**:
  - `python scripts/run_tests.py <feature> --official` chỉ chạy khi `intake.md` có `Chốt HITL #0`, `q-and-a.md` có `Chốt HITL #1`, `data-plan.md` có `Chốt HITL #2`; thiếu thì dừng trước khi kết nối.
  - Mỗi lần chính thức dựng CSDL mới từ bản chụp; ghi commit, `code_hash`, digest ảnh, SHA-256 bản chụp, baseline trước / sau, kết quả từng test, x/N của test đồng thời, mã thoát.
  - Lần chạy thử dùng `--draft`, không ghi `run-results/`; chỉ executor-sql chạy `--official`.
  - Số test đã chạy đối chiếu số TC tự động hoá (C-04); thiếu test không phải "đạt".
- **Vì sao**: cổng chỉ ghi trong tài liệu thì bị bỏ qua; kết quả không gắn phiên bản code và dữ liệu thì không tái hiện được (C-05); lần thử đè kết quả thật (LC-15).
- **Kiểm bằng**: máy: `run_tests.py` (cổng dạng `YYYY-MM-DD, <người duyệt>`, file đã commit gồm `requirement/requirement.md`, hồ sơ), `build_rtm.py` (mọi test của TC, TC không có kết quả); test đơn vị có ca đỏ cho từng cổng; CI sinh lại `rtm.md` và so bản commit; qa-reviewer CK-DB-19.
- **Hiệu lực**: Khuyến nghị
- **Nguồn**: P C-04, C-05; LC-15; K (kế hoạch của topic: cổng do script kiểm)

### DB-21. Bug cơ sở dữ liệu kèm SQL tái hiện tối thiểu trên bản chụp
- **Quy tắc**:
  - Bug ghi engine, phiên bản, SHA-256 bản chụp, mức cô lập (khi liên quan), SQL tái hiện tối thiểu tham số hoá chạy được trên CSDL mới từ bản chụp, trạng thái trước / sau vài dòng đã che.
  - Severity theo C-16: sai tiền, mất dữ liệu quan trọng là Critical; dữ liệu sai không liên quan tiền thường High hay Medium theo ảnh hưởng.
  - Dữ liệu đã hỏng trước bản sửa có cần sửa dữ liệu không là câu hỏi riêng cho người duyệt.
- **Vì sao**: SQL tái hiện trên bản chụp ghim cho người sửa cùng điểm xuất phát; tiền và tồn kho là rủi ro cao nhất của CSDL nghiệp vụ.
- **Kiểm bằng**: qa-reviewer CK-DB-20; CK-DEF-03.
- **Hiệu lực**: Khuyến nghị
- **Nguồn**: P C-16; hướng dẫn QA v0.2 mục 5.6; hướng dẫn PM v0.2 mục 2.3 (f) ý 6

## Đã bỏ

Chưa có quy tắc bỏ.

## Nguồn

- Đề xuất DB-01 → DB-13 của hướng dẫn QA v0.2 mục 5.3 và hướng dẫn PM v0.2 mục 2.3 (bản lưu ở `reviews/`, chỉ ở kit); giữ số của đề xuất làm số chính thức; DB-14 → DB-21 mới từ dàn ý của hướng dẫn PM (rules mục 2 → 6), kế hoạch của topic và lần thử môi trường.
- Sửa theo kiểm nguồn 2026-12-23 ([sources-core.md](sources-core.md) mục 2.13): URL tài liệu PostgreSQL đổi sang bản 18 (DB-01, DB-06); thêm `40P01`, timeout (DB-06); nguồn psycopg cho DB-08; căn cứ giấy phép là Pagila (DB-13); bỏ nguồn của đồ án chưa đăng ký ở DB-09, DB-10.
- Hiệu lực: DB-14 theo C-47; DB-04 theo P; phần Bắt buộc của DB-03, DB-11, DB-12, DB-19 theo nguồn P đã trích; còn lại Khuyến nghị tới khi đồ án thật dùng.
