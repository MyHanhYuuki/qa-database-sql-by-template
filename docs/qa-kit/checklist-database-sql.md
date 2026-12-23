# Checklist riêng của qa-reviewer cho kiểm thử cơ sở dữ liệu (checklist-database-sql)

Họ checklist `CK-DB` mà qa-reviewer đọc sau họ chung khi soát một feature cơ sở dữ liệu; mỗi mục trỏ quy tắc `DB-nn`.

- **Họ**: `CK-DB-01` → `CK-DB-21`
- **Đọc sau**: họ chung ở agent qa-reviewer
- **Dùng ở bước**: `[0a]` (đích), `[1]`, `[2]`, `[3]`, `[4]`, `[6]`, `[7]`, `[8]`
- **Quy tắc**: [rules-database-sql.md](rules-database-sql.md)

## Quy ước

- Mỗi mục một dòng `- [ ] **CK-DB-nn** …`, mã theo luật số ở [doc-standard-core.md](doc-standard-core.md) mục 9; mục bỏ giữ mã, thêm "(đã bỏ ở vX.Y, lý do)".
- Mức phát hiện theo [pipeline-principles-core.md](pipeline-principles-core.md) mục 4.2; mục gắn với quy tắc Bắt buộc mà không đạt là ít nhất Lớn.
- Topic không có topic nền: các dòng trích mã `PW-` trong họ chung của qa-reviewer không áp ở topic này.
- Một họ `CK-DB` chia theo mục, không tách họ theo bước (như họ `CK-PF`).

## 1. Lệnh của reviewer ở topic này

| Việc | Lệnh | Ghi chú |
|---|---|---|
| Máy kiểm tài liệu, máy kiểm SQL | `python scripts/check_docs.py`, `python scripts/check_sql.py` | Chạy trước lượt soát; tham số ở [tooling-database-sql.md](tooling-database-sql.md) mục 4 |
| Test đơn vị của script | `pytest tests/unit` | Mỗi cách báo đạt sai có ca đỏ ([pipeline-database-sql.md](pipeline-database-sql.md) mục 6.2) |
| Chạy lại để kiểm chứng | `python scripts/run_tests.py <feature> --draft` | Không ghi `run-results/`; CSDL dùng một lần, không đụng template |
| Đếm lại một số liệu | Truy vấn chỉ đọc trong giao dịch rollback trên CSDL dùng một lần | Đơn vị đếm ghi trước (DB-09; C-14) |

## 2. Bất biến, ràng buộc, oracle (bước `[1]`, `[2]`)

- [ ] **CK-DB-01** Mỗi bất biến `INV-nn` có câu kiểm được, nguồn đã duyệt, truy vấn trả chỉ dòng vi phạm; kỳ vọng tính độc lập, không gọi chính function, view, câu SQL đang test; bất biến suy từ dữ liệu hiện có ghi là quan sát (DB-03, DB-19; C-09)
- [ ] **CK-DB-02** Ràng buộc trong phạm vi (khoá chính, `UNIQUE` gồm ca nhiều dòng `NULL`, khoá ngoại, `NOT NULL`, `CHECK`, trigger) có TC; giá trị biên chỉ cho phân vùng có thứ tự (CTFL v4.0.1 mục 4.2.2); trigger có bảng quyết định theo điều kiện (DB-03)
- [ ] **CK-DB-05** Mỗi truy vấn vi phạm có đối chứng âm đã đỏ trong giao dịch rồi rollback, chạy qua `neg(conn, "INV-nn", …)` với truy vấn của `casebook.md`; đối chứng thử cả miền dữ liệu gốc không có; join không bỏ âm thầm dòng cần thấy (DB-03, DB-09)
- [ ] **CK-DB-06** Mọi thao tác bị từ chối và mọi nhánh lỗi giữa giao dịch có bước đọc lại mọi bảng liên quan so mốc trước thao tác (DB-04, DB-05)
- [ ] **CK-DB-10** Mỗi số liệu có đơn vị; đếm khoá phân biệt khi join; bản ghi thử lại không cộng thêm (DB-09)
- [ ] **CK-DB-11** Cột chữ tiếng Việt có TC độ dài, có dấu / không dấu, hoa thường, NFC / NFD theo quy ước đã duyệt, hay câu hỏi khi chưa có quy ước (DB-10)
- [ ] **CK-DB-21** Bảng phủ đối tượng CSDL × loại kiểm (ràng buộc, logic trong CSDL, truy vấn, giao dịch, đồng thời, migration, quyền) có mặt; ô ngoài phạm vi ghi lý do, phần chưa phủ vào mục "Cải tiến trong tương lai" của báo cáo hoàn tất (quyết định chủ kit 36)

## 3. Đích, vai, bản chụp, kế hoạch dữ liệu (bước `[0a]`, `[0]`, `[2]`)

- [ ] **CK-DB-14** Mọi kết nối tới `host:cổng` trong `qa-targets.json`; cổng PostgreSQL chỉ trên `127.0.0.1`; lệnh ghi, phá huỷ chỉ trên CSDL dựng lại được từ bản chụp (DB-14)
- [ ] **CK-DB-03** Engine, phiên bản, digest ảnh, SHA-256 bản chụp, phiên bản schema ghi trong mỗi lần chạy chính thức; test cô lập, migration chạy trên engine giống đích (DB-01)
- [ ] **CK-DB-04** Test chạy bằng vai không superuser có quyền tối thiểu; nạp, migration bằng vai chủ; function `SECURITY DEFINER` được ghi rõ khi test quyền (DB-02)
- [ ] **CK-DB-13** Chỉ dữ liệu giả; bằng chứng vài dòng, đã che email, số điện thoại; bản chụp ghi URL ghim, SHA-256, giấy phép ở `db/snapshots.json` và phiếu setup-env; không file dữ liệu tải về nào được commit (DB-12, DB-13)
- [ ] **CK-DB-15** Bản chụp nạp bằng `ON_ERROR_STOP` có kiểm mã thoát, đã chạy file chuẩn bị, có baseline lúc nạp; template mang `IS_TEMPLATE`, `ALLOW_CONNECTIONS false` (DB-15)
- [ ] **CK-DB-16** `data-plan.md` chia ba lớp dữ liệu (`snapshot`, `transaction`, `disposable`), mỗi TC có `data_layer` và cách cô lập; test phá huỷ có người duyệt và chỉ chạy trên CSDL dùng một lần; luật cho cột đổi theo trigger đã ghi (DB-18, DB-17)

## 4. Code test và lần chạy (bước `[3]`, `[4]`, `[7]`)

- [ ] **CK-DB-17** Fixture mở giao dịch ngoài và kiểm trạng thái trước khi đưa kết nối cho test; test không tự `commit()`; test cần commit chạy trên CSDL dùng một lần; `CREATE DATABASE` qua kết nối autocommit (DB-16)
- [ ] **CK-DB-09** Truy vấn tham số hoá, tên động qua `Identifier`; `check_sql.py` 0 lỗi; lọc theo id hay mã lần chạy (DB-08)
- [ ] **CK-DB-07** Test đồng thời có mức cô lập, thứ tự thao tác từng phiên, timeout, mong đợi cho `40001` / `40P01`; kết quả báo x/N với N định trước (DB-06; C-49)
- [ ] **CK-DB-08** Migration có lên, xuống, lên lại; kiểm trước / sau gồm tổng và băm theo nhóm, cột đổi theo trigger, tương thích ghi của code cũ, `lock_timeout` (DB-07)
- [ ] **CK-DB-18** Baseline số dòng sau bằng trước ở mọi lần chạy chính thức được tính; lần lệch có nhãn và không chấm test nào (DB-17)
- [ ] **CK-DB-19** Lần chạy chính thức qua `run_tests.py --official` với ba nhãn cổng đã điền; hồ sơ đủ commit, `code_hash`, digest, SHA-256, baseline, x/N, mã thoát; số test đã chạy khớp số TC tự động hoá (DB-20; C-04)
- [ ] **CK-DB-12** Dữ liệu phải commit ngoài CSDL dùng một lần được dọn theo id, con trước cha; dọn lỗi có báo; cuối đợt sót 0 (DB-11)

## 5. Bug (bước `[6]`)

- [ ] **CK-DB-20** Bug có SQL tái hiện tối thiểu chạy được trên CSDL mới từ bản chụp, engine, phiên bản, SHA-256, mức cô lập khi liên quan, trạng thái trước / sau đã che; severity theo C-16, sai tiền là Critical (DB-21)

## Nguồn

- Họ `CK-DB` theo hướng dẫn QA v0.2 mục 5.5 (13 mục, giữ số tạm làm số chính thức); CK-DB-14 → CK-DB-20 cho các quy tắc mới DB-14 → DB-21; CK-DB-21 từ quyết định chủ kit 36 (bảng phủ); tên họ theo G-13 ([doc-standard-core.md](doc-standard-core.md) mục 9).
- Hướng dẫn PM v0.2 mục 2.3 (e) đề xuất bốn họ `CK-DATA`, `CK-DBSG`, `CK-DBEX`, `CK-MIG`; kit dùng một họ `CK-DB` chia theo mục (như họ `CK-PF`), theo kế hoạch của topic.
- Giá trị biên chỉ cho phân vùng có thứ tự: ISTQB CTFL v4.0.1 mục 4.2.2 ([sources-core.md](sources-core.md) mục 2.13).
