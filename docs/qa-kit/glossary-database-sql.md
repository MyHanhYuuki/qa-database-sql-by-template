# Thuật ngữ kiểm thử cơ sở dữ liệu SQL (glossary-database-sql)

Thuật ngữ riêng của topic `database-sql`; thuật ngữ chung ở `glossary-core.md`.

- **Dùng khi**: gặp thuật ngữ lạ trong quy tắc, pipeline, checklist của topic
- **Nguồn**: trang chính thức ghi ở [sources-core.md](sources-core.md) mục 2.13; định nghĩa viết lại bằng lời của kit
- **Phiên bản công cụ**: PostgreSQL 18, psycopg 3, pytest 9 (bản ghim ở [tooling-database-sql.md](tooling-database-sql.md) mục 1)

## Thuật ngữ

| Thuật ngữ | Nghĩa trong kit | Ví dụ trong topic |
|---|---|---|
| Ràng buộc (constraint) | Điều kiện CSDL tự ép trên dữ liệu: `CHECK`, `NOT NULL`, `UNIQUE`, khoá chính, khoá ngoại, exclusion | Chèn trùng khoá chính bị từ chối (CK-DB-02) |
| `UNIQUE` và `NULL` | Mặc định hai giá trị `NULL` không coi là bằng nhau nên nhiều dòng `NULL` vẫn qua `UNIQUE`; `UNIQUE NULLS NOT DISTINCT` đổi hành vi này | Ca biên của TC ràng buộc |
| Toàn vẹn tham chiếu | Mọi giá trị khoá ngoại trỏ tới dòng có thật ở bảng cha; cột bên con không tự có chỉ mục | Truy vấn dòng mồ côi trả 0 dòng |
| Bất biến nghiệp vụ (`INV-nn`) | Câu kiểm được về dữ liệu luôn phải đúng, có nguồn đã duyệt; là test basis của topic | Tổng hoá đơn bằng tổng đơn giá × số lượng của các dòng |
| Truy vấn vi phạm | Truy vấn tham số hoá trả chỉ các dòng sai bất biến; 0 dòng là đạt | `casebook.md` (DB-03) |
| Đối chứng âm | Dữ liệu cố ý vi phạm bất biến, tạo trong giao dịch của test rồi rollback, để chứng minh truy vấn vi phạm trả đúng dòng đó; truy vấn chưa đỏ trên đối chứng âm là oracle chưa chứng minh | Hoá đơn có dòng `quantity` = 2 mà tổng không đổi |
| Đối soát (reconciliation) | So hai phía (nguồn → đích, tổng → chi tiết): số dòng, tổng theo khoá, dòng thiếu, dòng thừa, dòng lệch | Tổng `invoice.total` so tổng `invoice_line` |
| Mức cô lập (isolation level) | Mức tách giao dịch đồng thời theo chuẩn SQL: Read Uncommitted, Read Committed, Repeatable Read, Serializable; PostgreSQL chạy Read Uncommitted như Read Committed, mặc định Read Committed | Test đồng thời ghi mức (DB-06) |
| Các hiện tượng đọc | Dirty read (đọc dữ liệu chưa commit), nonrepeatable read (đọc lại một dòng thấy khác), phantom read (chạy lại điều kiện thấy tập dòng khác), serialization anomaly (kết quả khác mọi thứ tự chạy lần lượt) | Bảng hiện tượng theo mức ở PostgreSQL 18 mục 13.2 |
| Lost update, write skew | Lost update: hai giao dịch đọc rồi ghi cùng dòng, lần ghi sau đè lần trước. Write skew: hai giao dịch đọc chung, ghi hai dòng khác nhau, cùng làm vỡ một bất biến | Lần thử môi trường: lost update 20 / 20 ở Read Committed |
| Lỗi tuần tự hoá (`40001`) | Lỗi PostgreSQL trả ở Repeatable Read, Serializable khi không giữ được thứ tự tuần tự; ứng dụng phải chạy lại cả giao dịch | psycopg `SerializationFailure` |
| Deadlock (`40P01`) | Hai giao dịch chờ khoá của nhau; PostgreSQL tự phát hiện, huỷ một bên. Không có deadlock thì phiên chờ khoá chờ vô hạn, nên test đặt `lock_timeout` (`55P03` khi hết giờ) | psycopg `DeadlockDetected`, `LockNotAvailable` |
| Migration | Thay đổi schema có đánh số, chạy lên (`up`) và xuống (`down`); test chạy lên, xuống, lên lại | `db/migrations/NNN_<tên>.up.sql` |
| Mở rộng / thu hẹp (expand / contract) | Tách thay đổi phá huỷ thành hai đợt: thêm cấu trúc mới chạy song song với cũ, sau khi code đã chuyển mới bỏ cấu trúc cũ | Thêm cột mới nullable trước, bỏ cột cũ sau (DB-07) |
| Idempotent | Chạy lại nhiều lần cho cùng kết quả như chạy một lần | Script dọn chạy lại không lỗi |
| Bản chụp (`DS-xx`) | File dữ liệu mẫu tải theo URL ghim kèm SHA-256, nạp vào template | Pagila `pagila-v4.1.2`, Chinook `v1.4.5` |
| Template database | CSDL làm nguồn cho `CREATE DATABASE … TEMPLATE`; không được có kết nối nào khác lúc sao; vai không superuser chỉ sao được khi là chủ hay template mang `IS_TEMPLATE` | Template nạp từ bản chụp, khoá bằng `ALLOW_CONNECTIONS false` |
| CSDL dùng một lần | CSDL sao từ template cho một lần chạy hay một test cần commit, xoá sau khi xong | CSDL của test migration |
| Baseline số dòng | Số dòng mỗi bảng gốc đếm trước và sau lần chạy; sau phải bằng trước | `run-<UTC>.json` (DB-17) |
| Ba lớp dữ liệu | `snapshot`: bản sao của lần chạy, chỉ đọc; `transaction`: ghi trong giao dịch ngoài, rollback; `disposable`: CSDL dùng một lần cho test cần commit | Cột `data_layer` (DB-18) |
| Savepoint | Điểm trong giao dịch để quay lui một phần; `with conn.transaction()` của psycopg tạo savepoint khi đã có giao dịch, tạo giao dịch thật (commit lúc ra khối) khi chưa có | LDB-01 |
| Sequence | Bộ sinh số cho cột tự tăng; thay đổi thấy ngay với giao dịch khác và không quay lui khi rollback | Baseline không so giá trị sequence |
| `SECURITY DEFINER` | Function chạy với quyền của chủ function, không của vai gọi | `rewards_report` của Pagila |
| `search_path` | Danh sách schema mà tên không kèm schema được tìm theo thứ tự | Function của Pagila cần `public` trong `search_path` |
| `EXPLAIN`, `EXPLAIN ANALYZE` | Xem kế hoạch thực thi; `ANALYZE` chạy thật câu lệnh, nên câu ghi chỉ chạy trong giao dịch rollback | Khám phá ở bước 1 |
| Chất lượng dữ liệu | Mức dữ liệu đáp ứng yêu cầu; mô hình đặc tính ở ISO/IEC 25012:2008 (kit chỉ nhắc tên chuẩn) | Bất thường của dữ liệu mẫu thành câu hỏi ở bước 1 |

## Nguồn

- Định nghĩa theo tài liệu PostgreSQL 18 (mục 5.5 ràng buộc, 13.2 mức cô lập, 13.3 khoá, 13.5 lỗi tuần tự hoá, 22.3 template database, trang `CREATE DATABASE`, `EXPLAIN`), psycopg 3 (giao dịch, lỗi), ISO/IEC 25012:2008 (chỉ tên), đọc 2026-12-23 ([sources-core.md](sources-core.md) mục 2.13), viết lại bằng lời của kit; danh sách thuật ngữ theo hướng dẫn PM v0.2 mục 2.3 (e).
- Lost update, write skew, `55P03`: quan sát ở lần thử môi trường của topic 2026-12-23 (K).
