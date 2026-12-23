# Bài học riêng kiểm thử cơ sở dữ liệu (lessons-learned-database-sql)

Các sự cố đã xảy ra mà bài học chỉ đúng với kiểm thử cơ sở dữ liệu bằng SQL và psycopg, mỗi sự cố một mã `LDB-nn`.

- **Số mục**: 2 (`LDB-01` → `LDB-02`), theo ngày xảy ra
- **Bài học chung**: [lessons-learned-core.md](lessons-learned-core.md) (quy ước, vòng đưa bài học về kit)
- **Topic nền**: không có
- **Dùng khi**: qa-reviewer, test-design, script-gen-sql, executor-sql đọc trước khi làm

## Quy ước

- Cùng quy ước với [lessons-learned-core.md](lessons-learned-core.md) mục "Quy ước"; mã `LDB-nn` theo ngày xảy ra, cấp lúc đưa bài học về kit (luật số ở [doc-standard-core.md](doc-standard-core.md) mục 9).
- Dòng **Quy tắc liên quan** trích quy tắc bằng mã (`C-nn`, `DB-nn` ở [rules-database-sql.md](rules-database-sql.md)); "chưa" là bài học chưa thành quy tắc.
- Sự cố thật đã có mã ở core hay ở topic khác không cấp mã mới; mục 2 trỏ mã cũ.
- Chưa có đồ án cơ sở dữ liệu nào đóng. LDB-01, LDB-02 là sự cố gặp thật trong lần thử môi trường của topic (2026-12-23); bẫy chưa xảy ra không thành bài học, nằm ở quy tắc và ở [pipeline-database-sql.md](pipeline-database-sql.md) mục 6.2.

## 1. Tổng hợp

| Mã | Ngày | Việc | AI đóng góp | Sai sót / rủi ro phát hiện | Kiểm soát của người | Lần sau soi chỗ nào |
|---|---|---|---|---|---|---|
| LDB-01 | 2026-12-23 | Thử quyền của vai test trên CSDL mẫu, định rollback cuối cùng | Viết script bọc mỗi thao tác trong `with conn.transaction()` trên kết nối chưa có giao dịch | Mọi thao tác "được" đã commit: bảng thêm dòng, bảng thử còn lại; phải nạp lại CSDL | Phát hiện khi đếm lại số dòng; thêm phép so baseline sau = trước | Fixture có mở giao dịch ngoài và kiểm trạng thái không; lần chạy có so baseline không (DB-16, DB-17) |
| LDB-02 | 2026-12-23 | Nạp bản chụp vào ảnh PostgreSQL thiếu extension cần cho một bảng | Chạy `psql -f` không có `ON_ERROR_STOP` | psql chạy tiếp qua 9 lỗi; phần còn lại nạp được nên lần nạp trông như xong dù thiếu một bảng | Đọc log nạp; thêm `-v ON_ERROR_STOP=1` và kiểm mã thoát | Script nạp có dừng ở lỗi đầu và kiểm mã thoát không; đếm bảng so danh sách của bản chụp (DB-15) |

## 2. Bài học đã có mã, áp cho topic này

| Mã | Nội dung | Áp ở topic này |
|---|---|---|
| LPW-08 | Oracle luôn đúng hay luôn sai mà không ai thấy | Mỗi truy vấn vi phạm có đối chứng âm đã đỏ (DB-03) |
| LPW-15, LC-17 | File CRLF làm script đọc thiếu mà không báo lỗi | File SQL, CSV, khuôn của feature lưu LF; `check_docs.py` chạy trước khi nộp |
| LC-15 | Lần chạy thử đè kết quả thật | `--draft` ra thư mục nháp, chỉ executor-sql chạy `--official` (DB-20) |
| LC-19 | Severity bị hạ vì là hệ thống demo | Severity theo C-16, không hạ vì dữ liệu mẫu (DB-21) |
| LC-21 | Phiên đứt giữa chừng, agent chưa ghi file nên mất công | Agent ghi file từng phần; lần chạy dài ghi kết quả theo test |

## 3. Chi tiết

### LDB-01. `with conn.transaction()` commit khi chưa có giao dịch ngoài

- **Chuyện xảy ra**: script thử quyền của vai test bọc mỗi thao tác (chèn lượt thuê, chèn thanh toán, xoá dòng, tạo bảng thử) trong `with conn.transaction()` trên kết nối psycopg chưa mở giao dịch, định cuối cùng gọi `rollback()` để huỷ hết. Mọi thao tác thành công đã được commit: bảng lượt thuê và thanh toán mỗi bảng thêm một dòng, bảng diễn viên của phim bớt một dòng, bảng thử còn lại.
- **Phát hiện**: đếm lại số dòng sau lần thử.
- **Xử lý**: nạp lại CSDL; fixture mở giao dịch ngoài bằng một lệnh đầu và kiểm trạng thái kết nối trước khi đưa cho test; phiên bản "đỏ" của fixture (không mở giao dịch ngoài) cho test đạt nhưng phép so baseline ở teardown báo lỗi.
- **Bài học**: `transaction()` của psycopg tạo giao dịch thật và commit lúc ra khối khi chưa có giao dịch bên ngoài, chỉ là savepoint khi đã có; rollback của test phải do fixture giữ, và phép so baseline sau = trước là lưới cuối bắt rò.
- **Quy tắc liên quan**: DB-16, DB-17
- **Nguồn**: K lần thử môi trường của topic 2026-12-23; O psycopg 3 "Transactions management"

### LDB-02. Nạp không dừng ở lỗi đầu, thiếu bảng mà vẫn trông như xong

- **Chuyện xảy ra**: nạp schema và dữ liệu Pagila vào ảnh PostgreSQL 18.7 không có extension `vector`, bằng `psql -f` không đặt `ON_ERROR_STOP`. psql in 9 lỗi (đều về extension và bảng cần nó) rồi chạy tiếp; các bảng khác có đủ dòng.
- **Phát hiện**: đọc log nạp; đặt `-v ON_ERROR_STOP=1` thì psql dừng ngay ở lỗi đầu.
- **Xử lý**: chọn ảnh có extension, ghim digest; script nạp đặt `ON_ERROR_STOP=1` và kiểm mã thoát.
- **Bài học**: lần nạp dữ liệu mẫu phải dừng ở lỗi đầu và kiểm mã thoát; thiếu một bảng không làm hỏng các bảng khác nên không lộ khi chỉ nhìn vài bảng.
- **Quy tắc liên quan**: DB-15, DB-13
- **Nguồn**: K lần thử môi trường của topic 2026-12-23

## Nguồn

- Mục 1, 3: lần thử môi trường của topic ngày 2026-12-23 (K, ý của kit), viết gọn; hiệu lực của phần thêm là Khuyến nghị.
- Mục 2: [lessons-learned-core.md](lessons-learned-core.md) và bài học của topic `web-api-playwright` (mã gốc, không copy sang đồ án này).
- Ba đề xuất bài học của hướng dẫn QA v0.2 mục 5.4 (bản lưu ở `reviews/`, chỉ ở kit) không cấp mã ở đây: sự cố "báo lỗi mà vẫn ghi" đã thành CK-API-02 của topic web và DB-04; sự cố đếm bản ghi thay đơn vị là của một đồ án chưa đăng ký nguồn ở [sources-core.md](sources-core.md) mục 1; sự cố CRLF đã có mã LPW-15, LC-17.
