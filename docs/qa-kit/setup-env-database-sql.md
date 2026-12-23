# Phiếu môi trường của đồ án kiểm thử cơ sở dữ liệu (setup-env-database-sql)

Phiếu người dùng điền trước khi mở đồ án kiểm thử cơ sở dữ liệu, và việc AI làm sau đó.

- **Ai điền**: AI điền trước từ `intake.md`, chủ đồ án xác nhận trước bước 0
- **Ô bắt buộc**: cột "Bắt buộc" ghi Có; ô trống thì AI hỏi, gom một lần (C-19)
- **Bí mật**: chỉ ghi tên biến; giá trị gõ ở dòng lệnh (tooling mục 3; C-39)
- **Danh sách kiểm**: CK-KICKOFF-01 → 06 ([kickoff-checklist-core.md](kickoff-checklist-core.md) mục 1); DB-12 → DB-15

## Cách điền

- Giá trị đọc được từ tài liệu đã có ở mục "Nháp setup-env" của `qa-runs/<feature>/intake.md`; chỉ hỏi ô còn `Thiếu`.
- Điền cột **Giá trị** ngay trong bản copy `docs/qa-kit/setup-env-database-sql.md` của đồ án (CK-KICKOFF-02). Dùng dữ liệu mẫu của topic thì chép cột ví dụ sang cột giá trị rồi sửa ô khác đi; chép bằng script thì đọc lại file sau khi ghi và ghi cách làm ở `docs/ai-log.md`.
- Cột **Ví dụ (Pagila, Chinook)** là giá trị dùng khi viết topic: PostgreSQL 18.7 kèm pgvector 1.0.0 chạy cục bộ bằng Docker, Pagila `pagila-v4.1.2` và Chinook `v1.4.5` (lần thử môi trường 2026-12-23); không chép sang đồ án mới nếu hệ thống khác.
- Topic có lệnh ghi và migration: đích mặc định chỉ là địa chỉ cục bộ (`127.0.0.1`, tên dịch vụ Docker); đích khác cần văn bản cho phép của chủ dữ liệu ở phiếu HITL #0 (C-47, DB-14).
- Dữ liệu mẫu, ảnh PostgreSQL không đi kèm kit hay đồ án: chỉ ghi tên, phiên bản, link, checksum hay digest (DB-13).

## 1. Hệ CSDL và đích

| Ô | Giá trị | Bắt buộc | Ví dụ (Pagila, Chinook) | Dùng ở đâu |
|---|---|---|---|---|
| Hệ CSDL và phiên bản; lý do chọn bản | PostgreSQL 18.7: Pagila cần bản ≥ 18; bản 18 còn hỗ trợ tới 2030-11-14 | Có | PostgreSQL 18.7: Pagila cần bản ≥ 18; bản 19 ra 2026-11-19, bản 18 còn hỗ trợ tới 2030-11-14 | kế hoạch test, `run-results/` (DB-01) |
| Ảnh và digest | `pgvector/pgvector@sha256:63e9cea029fb69c2afb405eadc3e39e40d0619028d7745d203c04fd3352d3f2d` (tag `1.0.0-pg18`, PostgreSQL 18.7 kèm pgvector 1.0.0) | Có | `pgvector/pgvector:1.0.0-pg18@sha256:63e9cea029fb69c2afb405eadc3e39e40d0619028d7745d203c04fd3352d3f2d` (PostgreSQL 18.7 kèm pgvector 1.0.0 mà Pagila cần); không ghim tag trôi `pg18` | `docker-compose.yml`, `run-results/` |
| Danh sách đích được phép: mỗi đích `host:cổng`, vai trò | `postgresql://127.0.0.1:55432`: PostgreSQL của đồ án, từ máy; CI ánh xạ service về cùng cổng; không có CSDL dùng chung hay thật | Có | `127.0.0.1:<cổng của compose>` từ máy; tên dịch vụ của compose trong mạng Docker; CSDL dùng chung hay thật: không | `qa-targets.json` (có commit); máy kiểm đích ([tooling-database-sql.md](tooling-database-sql.md) mục 4) |
| Cổng chỉ mở trên `127.0.0.1`; tên biến kết nối | `127.0.0.1:55432`; biến `QA_DB_HOST`, `QA_DB_PORT`, `QA_DB_ADMIN_PASSWORD`, `QA_DB_TEST_PASSWORD` | Có | Cổng của compose chỉ trên `127.0.0.1`; tên biến kết nối theo [tooling-database-sql.md](tooling-database-sql.md) mục 3 | `docker-compose.yml`, `.env` |
| Shell, hệ điều hành | Windows 11, Docker Desktop (context `default`), Git Bash, Python 3.12.10; CI: Ubuntu, Python 3.12 | Có | Windows, Docker Desktop, Git Bash (lệnh `docker` có đường dẫn trong container cần `MSYS_NO_PATHCONV=1`), Python 3.12 | [tooling-database-sql.md](tooling-database-sql.md) mục 3 |

## 2. Bản chụp dữ liệu

| Ô | Giá trị | Bắt buộc | Ví dụ (Pagila, Chinook) | Dùng ở đâu |
|---|---|---|---|---|
| Bản chụp `DS-xx`: bộ dữ liệu, phiên bản, giấy phép, nguồn gốc | `DS-01` Pagila, commit `6ea53f8` (từ `pagila-v4.1.2`), PostgreSQL License, bản chuyển của Sakila; `DS-02` Chinook `v1.4.5` (MIT) chỉ cho test mẫu | Có | `DS-01` Pagila `pagila-v4.1.2` (PostgreSQL License; bản chuyển của Sakila, gốc Sakila thuộc MySQL AB, nay Oracle); `DS-02` Chinook `v1.4.5` (MIT) | `db/snapshots.json`, README đồ án (DB-13) |
| Nguồn tải ghim và SHA-256: Pagila | Như cột ví dụ (`db/snapshots.json`); kiểm khớp khi nạp 2026-12-23 | Có | Commit `6ea53f812254c91a602f61c0ef62beca3fa676b1`: `pagila-schema.sql` `071ee940a73c8f4fad2997185788065291607e2c55559e3747959e8275391536`; `pagila-data.sql` `a88efa94c7ae8bc9cf55def4efc9f164d064d5b9cd93f11719ba3b5ace1602f7` | `db/snapshots.json`; `load_snapshot.py` kiểm trước khi nạp |
| Nguồn tải ghim và SHA-256: Chinook | Như cột ví dụ; chỉ dùng cho test mẫu | Có | Asset của release `v1.4.5`: `Chinook_PostgreSql.sql` `e3fde5c1a5b51a2a91429a702c9ca6e69ba56e6c7f5e112724d70c3d03db695e` | như trên |
| Dòng bỏ khi nạp, lý do | Như cột ví dụ | Có | Chinook: ba dòng `DROP DATABASE IF EXISTS chinook;`, `CREATE DATABASE chinook;`, `\c chinook;` (script tự tạo CSDL); Pagila: không bỏ dòng nào | `db/snapshots.json` (DB-15) |
| Việc sau nạp | Như cột ví dụ (`db/prep_pagila.sql`) | Có | Pagila: gỡ quyền tạo bảng của `PUBLIC` trên schema `public`, làm mới materialized view `rental_by_category`, cấp quyền cho vai test, rồi `IS_TEMPLATE true`, `ALLOW_CONNECTIONS false` | `db/prep_<dataset>.sql` (DB-15) |
| Baseline số dòng lúc nạp | Pagila 16 bảng, 122 209 dòng; Chinook 11 bảng, 15 607 dòng (nạp 2026-12-23 khớp bản ghim) | Có | Pagila 16 bảng, 122 209 dòng; Chinook 11 bảng, 15 607 dòng (bảng gốc, không đếm phân vùng riêng) | `run_tests.py` so baseline của CSDL mới (DB-17) |
| Dữ liệu giả hay thật; trường cần che | Giả; bằng chứng chỉ ghi mã (`rental_id`, `payment_id`, `customer_id`), không ghi email, tên, địa chỉ | Có | Giả: tên khách giả; email Chinook dùng tên miền thật, email Pagila sinh tự động, staff Pagila có cột mật khẩu dạng hash: che trong bằng chứng | DB-12 |
| Thời gian nạp, sao | Nạp Pagila 15 s gồm tải; sao template dưới 1 s | Không | Nạp đầy đủ Pagila khoảng 5–6 giây; sao từ template 0,1–0,25 giây | ngân sách thời gian |

## 3. Vai và quyền

| Ô | Giá trị | Bắt buộc | Ví dụ (Pagila, Chinook) | Dùng ở đâu |
|---|---|---|---|---|
| Vai nạp bản chụp, chạy migration | `postgres` (superuser mặc định của ảnh) | Có | `postgres` (superuser mặc định của ảnh): Pagila gán chủ mọi đối tượng cho vai tên đúng `postgres`, nên compose giữ tên vai mặc định; migration trên bảng Pagila cần chủ đối tượng | `load_snapshot.py`, `migrate.py` (DB-02) |
| Vai test: thuộc tính, quyền | `qa_test`: `LOGIN`, `CREATEDB`, không superuser; quyền như cột ví dụ | Có | `qa_test`: `LOGIN`, `CREATEDB`, không superuser; `USAGE` schema `public`, `SELECT/INSERT/UPDATE/DELETE` bảng, `USAGE, SELECT` sequence, `EXECUTE` function; không `TRUNCATE`, không sửa cấu trúc bảng mẫu | `tests/conftest.py`, `run_tests.py` |
| Việc vai test làm được trong bản sao của mình | Như cột ví dụ | Có | Là chủ bản sao: tạo schema riêng, extension trusted, `ALTER DATABASE … SET`; không `DROP` / `ALTER` bảng của Pagila | phạm vi test quyền (DB-02) |
| Tên biến mật khẩu của từng vai | `QA_DB_ADMIN_PASSWORD` (`postgres`), `QA_DB_TEST_PASSWORD` (`qa_test`); giá trị ngẫu nhiên gõ ở dòng lệnh | Có | Theo [tooling-database-sql.md](tooling-database-sql.md) mục 3; giá trị gõ ở dòng lệnh, không ghi vào file của đồ án | C-39 |

## 4. Phạm vi và người quyết

| Ô | Giá trị | Bắt buộc | Ví dụ (Pagila, Chinook) | Dùng ở đâu |
|---|---|---|---|---|
| Feature đầu tiên → tên `<bộ dữ liệu>-<nhóm bảng hay luồng>`; đối tượng trong phạm vi | `pagila-rental-payment`: `rental`, `inventory`, `payment` (phân vùng), `film_in_stock`, `inventory_held_by_customer`, trigger `last_updated`, migration `001`, `002` của đồ án (hạn trả `due_date`) | Có | `pagila-rental-payment`: `rental`, `payment` (phân vùng), `inventory`, function `film_in_stock`, `inventory_held_by_customer`, trigger `last_updated`, một migration mở rộng / thu hẹp | [pipeline-database-sql.md](pipeline-database-sql.md) mục 7 |
| Ngoài phạm vi và lý do | Tối ưu truy vấn sâu; sao lưu, khôi phục; phần vector; `get_customer_balance`, `rewards_report`; trạng thái khách (`intake.md` mục 5) | Có | Tối ưu truy vấn sâu; sao lưu, khôi phục; phần `film_embedding` (vector) | bảng phủ, báo cáo hoàn tất |
| Người duyệt test phá huỷ (chủ dữ liệu) | orchestrator theo ủy quyền của chủ đồ án; chỉ trên CSDL dùng một lần | Có | Chủ đồ án; chỉ trên CSDL dùng một lần | `data-plan.md`, HITL #2 |
| Số lần N của test đồng thời | 20 lần mỗi kịch bản | Có | 20 lần mỗi kịch bản | `data-plan.md`, x/N (DB-06) |
| Chủ đồ án; người duyệt HITL #0 → #3, commit / push | Chủ đồ án; đợt 2026-12-23 ủy quyền HITL #0 → #3 cho orchestrator, PM + QA xác nhận sau | Có | Chủ đồ án | [pipeline-database-sql.md](pipeline-database-sql.md) mục 5.1 |
| Repo đích; công khai hay riêng tư | `MyHanhYuuki/qa-database-sql-by-template`, công khai | Có | Công khai được (dữ liệu giả, file dữ liệu không commit) | C-41 |
| Tác giả commit | `MyHanhYuuki`, email noreply của GitHub (git config của repo) | Có | Một tác giả cố định, email noreply của GitHub | `CLAUDE.md` của đồ án (C-37) |
| Công cụ quét bí mật trước commit (cài thêm phải hỏi, C-44) | Gitleaks bằng ảnh Docker ghim digest (máy) và workflow `gitleaks.yml` (CI); trước mỗi commit quét chuỗi theo mẫu | Không | Gitleaks, hoặc chưa cài: ghi rủi ro | C-39 |

## 5. Sau khi phiếu điền xong

AI làm theo thứ tự, báo tiến độ sau mỗi mốc (C-27). Trước mục này: tiếp nhận `[0a]` và HITL #0 đã chốt.

1. Kiểm phiếu: mọi ô Bắt buộc có giá trị, không chứa mật khẩu (CK-KICKOFF-02, 03).
2. Copy kit (`kickoff-copy.mjs --topic=database-sql`), kiểm bản copy (CK-KICKOFF-07 → 10).
3. Bước 0 theo [pipeline-database-sql.md](pipeline-database-sql.md) mục 4 (thẻ "Bước 0") và [tooling-database-sql.md](tooling-database-sql.md) mục 3, 6.
4. `CLAUDE.md`, `docs/ai-log.md`, kế hoạch test (hai dòng hệ thống được test, bảng phủ dự kiến), requirement của feature đầu (CK-KICKOFF-12 → 17). Bất biến không viết ở đây: test-design viết nháp ở bước 1, duyệt ở HITL #1.

## Nguồn

- Khung theo `setup-env-performance-k6.md` của kit; ô theo hướng dẫn PM v0.2 mục 2.3 (e) (bản lưu ở `reviews/`, chỉ ở kit).
- Phiên bản PostgreSQL, giấy phép và checksum của Pagila, Chinook, ảnh pgvector: kiểm nguồn 2026-12-23 ([sources-core.md](sources-core.md) mục 2.13).
- Vai, quyền, việc sau nạp, baseline, thời gian: lần thử môi trường của topic 2026-12-23 (K).
- Hai dòng hệ thống được test: [doc-standard-core.md](doc-standard-core.md) mục 15 quy tắc 6.
