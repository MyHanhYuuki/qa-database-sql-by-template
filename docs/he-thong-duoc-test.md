# Hệ thống được test: Pagila trên PostgreSQL cục bộ

Bộ dữ liệu mẫu Pagila, nguồn tải, cách dựng và dựng lại môi trường chạy test, giấy phép.

- **Bộ dữ liệu**: Pagila, commit `6ea53f812254c91a602f61c0ef62beca3fa676b1` (từ bản `pagila-v4.1.2`), mã bản chụp DS-01
- **Engine**: PostgreSQL 18.7 kèm pgvector 1.0.0, ảnh `pgvector/pgvector@sha256:63e9cea0…3d2d` (tag `1.0.0-pg18`)
- **Đích**: `postgresql://127.0.0.1:55432` (`qa-targets.json`)
- **Cập nhật**: 2026-12-23

## Nguồn

- Repo Pagila: https://github.com/devrimgunduz/pagila (PostgreSQL License từ bản 4.1.2). Pagila là bản chuyển sang PostgreSQL của bộ dữ liệu mẫu Sakila; Sakila gốc thuộc MySQL AB, nay thuộc Oracle. Đồ án không chép mô tả hay sơ đồ từ tài liệu Sakila.
- Hai file `pagila-schema.sql`, `pagila-data.sql` tải theo URL ghim commit, SHA-256 ở `db/snapshots.json`: `071ee940…1536` (schema), `a88efa94…02f7` (data).
- Pagila không có đặc tả nghiệp vụ. Quy tắc mà test dựa vào là requirement mô phỏng của đồ án (`qa-runs/pagila-rental-payment/requirement/requirement.md`).

## Bản công khai và bản chạy test

| | Bản công khai | Bản chạy test |
|---|---|---|
| Là gì | Hai file SQL trong repo Pagila | CSDL `pagila` nạp từ hai file đó vào PostgreSQL trong Docker |
| Phiên bản | Nhánh chính đổi theo thời gian | Commit ghim, SHA-256 kiểm khi nạp |
| Vai trò | Để người đọc tìm hiểu, tự dựng | Template khoá kết nối; mỗi lần chạy sao một CSDL dùng một lần |

Không có hệ thống "đang chạy" của bên khác: test chạy trên bản sao của chính đồ án, nên lệnh ghi, migration, `DROP DATABASE` không chạm dữ liệu của ai.

## Dựng và dựng lại

1. `docker --context default compose up -d --wait`: container `qa-db`, cổng chỉ trên `127.0.0.1:55432`, mật khẩu `postgres` từ biến môi trường.
2. `python db/load_snapshot.py`: tải hai file (lần đầu), kiểm SHA-256, nạp bằng `psql -v ON_ERROR_STOP=1`, chạy `db/prep_pagila.sql` (gỡ quyền tạo bảng của `PUBLIC`, làm mới materialized view, cấp quyền cho `qa_test`), so số dòng với bản ghim, đánh dấu template không nhận kết nối.
3. Mỗi lần chạy, `scripts/run_tests.py` sao template thành `qa_run_<UTC>_pagila`, đếm baseline (số dòng, băm nội dung mỗi bảng, dấu vân tay danh mục) trước và sau, rồi xoá bản sao.

| Mốc | Lần đo 2026-12-23 |
|---|---|
| Nạp Pagila gồm tải | 15,1 s; 16 bảng gốc, 122 209 dòng, khớp bản ghim |
| Sao template | dưới 1 s |
| Lần nháp của feature | khoảng 60 s, 29 test cho 25 TC (TC-001 có 2 test, TC-021 tham số hoá 4 lệnh) |

## Vai

| Vai | Thuộc tính | Dùng cho |
|---|---|---|
| `postgres` | superuser mặc định của ảnh; chủ mọi đối tượng của Pagila | Nạp bản chụp, migration (qua `run_tests.py`, pytest không có mật khẩu) |
| `qa_test` | `LOGIN`, `CREATEDB`, không superuser; `SELECT/INSERT/UPDATE/DELETE`, `EXECUTE` | Mọi test, khám phá chỉ đọc, sao template |

## Giấy phép

Pagila phát hành theo PostgreSQL License; PostgreSQL theo PostgreSQL License; pgvector theo PostgreSQL License. Repo này không chứa file dữ liệu hay ảnh Docker của các dự án đó: dữ liệu tải theo URL ghim vào `db/downloads/` (trong `.gitignore`), ảnh kéo theo digest.
