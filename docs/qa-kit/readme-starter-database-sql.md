# Code mẫu của topic database-sql

Bản chụp dữ liệu ghim, fixture giao dịch rollback, CSDL dùng một lần, script chạy, máy kiểm và test mẫu của topic CSDL, đã chạy thử trên PostgreSQL 18.7 cục bộ.

- **Đích khi copy**: gốc repo đồ án; README này thành `docs/qa-kit/readme-starter-database-sql.md`
- **Cần**: Python ≥ 3.12, Docker; gói ghim ở `requirements-lock.txt` (có hash)
- **Chạy được ngay**: cài gói, `python -m pytest tests/unit`, `python scripts/check_sql.py`, `python scripts/check_docs.py`
- **Cần chỉnh**: theo `tooling-database-sql.md` mục 6

## Mục tiêu

- Mọi lần chạy bắt đầu từ cùng bản chụp: dữ liệu tải theo URL và SHA-256 ghim, nạp một lần vào template, mỗi lần chạy sao một bản mới.
- Một lần chạy không thể báo đạt sai: lần chạy lỗi, CSDL bẩn, baseline lệch, test bị bỏ qua, oracle trùng câu SQL đang test đều cho kết cục khác `passed`; mỗi cách có một test đơn vị đỏ (`tests/unit/test_false_green.py`, `test_guards_db.py`).
- Quy ước link: README này được copy sang `docs/qa-kit/`, còn code mẫu vào gốc repo, nên mọi tên file ghi trong dấu `…`, không làm link.

## File

| File | Là gì | Dùng khi nào | Ai đọc, ai ghi | Chỉnh cho CSDL khác |
|---|---|---|---|---|
| `.gitattributes` | Lưu văn bản LF ở mọi máy | Copy cùng code mẫu, trước commit đầu | Người dựng dự án | Không |
| `.gitignore` | Không commit môi trường ảo, cache, dữ liệu tải về (`db/downloads/`), lần chạy nháp (`test-results/`), `.env` | Trước commit đầu | Người dựng dự án | Thêm dòng cho thư mục riêng |
| `.github/workflows/checks.yml` | CI: PostgreSQL service ảnh ghim digest, cài gói có hash, test đơn vị, máy kiểm, nạp bản chụp, test CSDL thật, lần nháp mọi feature, RTM sinh lại so bản commit; mật khẩu ngẫu nhiên; quyền chỉ đọc, action ghim SHA | Mỗi push lên `main`, mỗi pull request | Người dựng dự án | Nhánh chính khác `main` |
| `pyproject.toml` | Gói trực tiếp ghim bản; cấu hình pytest (`pythonpath` `scripts`, `db`; marker; `xfail_strict`) | Mọi lệnh pytest | Mọi agent chạy lệnh | `name` do `kickoff-copy.mjs --name` đặt |
| `requirements-lock.txt` | Mọi gói, đúng bản, có hash (`pip install --require-hashes`) | Bước 0, CI | pip | Sinh lại khi đổi `pyproject.toml` (lệnh ở đầu file) |
| `docker-compose.yml` | PostgreSQL 18.7 + pgvector ghim digest, cổng chỉ `127.0.0.1:55432`, mật khẩu superuser từ biến môi trường | Dựng môi trường | executor-sql | Ảnh, digest, cổng của CSDL mới |
| `qa-targets.json` | Đích được phép `postgresql://host:cổng` | Sau HITL #0; mọi kết nối | Người dựng dự án ghi; `lib/env.py`, `check_target.py` đọc | Đích đã duyệt ở phiếu setup-env |
| `db/snapshots.json` | Bản chụp DS-xx: URL + SHA-256 ghim, dòng cần bỏ, số dòng mỗi bảng | `load_snapshot.py`, `run_tests.py` | Người dựng dự án | Bản chụp của CSDL mới |
| `db/load_snapshot.py` | Tải, kiểm SHA-256, nạp bằng psql `ON_ERROR_STOP=1`, quyền vai test, so số dòng, đánh dấu template không nhận kết nối; kiểm container (context, digest, cổng) trước `docker exec` | Một lần mỗi container, khi đổi bản chụp | orchestrator | Không (giá trị ở `snapshots.json`) |
| `db/prep_pagila.sql` | Việc sau nạp Pagila: gỡ `CREATE` trên `public`, cấp quyền `qa_test`, làm mới materialized view | `load_snapshot.py` chạy | Người dựng dự án | Một file `prep_<dataset>.sql` mỗi bản chụp |
| `db/prep_chinook.sql` | Việc sau nạp Chinook: gỡ `CREATE` trên `public`, cấp quyền `qa_test` | `load_snapshot.py` chạy | Người dựng dự án | Như trên |
| `db/migrations/001_rental_channel.up.sql` | Migration mẫu lên: thêm cột, backfill kích trigger `last_updated` | Test migration mẫu | script-gen-sql | Migration của đồ án |
| `db/migrations/001_rental_channel.down.sql` | Migration mẫu xuống: gỡ cột (`last_update` giữ giá trị mới) | Test migration mẫu | script-gen-sql | Như trên |
| `scripts/run_tests.py` | Một lần chạy `--official` / `--draft`: cổng người, file đã commit, digest ảnh, `check_sql`, đích; bản sao mới từ template, baseline trước / sau, pytest theo feature (môi trường không có mật khẩu quản trị, migration qua cổng riêng), kết cục, ghi `run-<UTC>.json` + `.log` | Mọi lần chạy test CSDL | executor-sql (chính thức), script-gen-sql (nháp) | Không |
| `scripts/migrate.py` | `up` / `down --db=<bản sao>`, bảng phiên bản, mỗi phiên bản một giao dịch, vai `postgres` | Test migration, thử tay | script-gen-sql | Không |
| `scripts/check_sql.py` | Máy kiểm tĩnh test CSDL: SQL-1 → SQL-7 | Trước lần chạy (`run_tests.py` gọi), CI | script-gen-sql, qa-reviewer | Không |
| `scripts/check_docs.py` | Máy kiểm tài liệu: LF, link, khuôn `test-cases.csv`, mã, sổ đối soát, cổng, riêng tư, mật khẩu trong kết quả, chữ hẹn theo bước | Trước lượt soát, CI | Mọi agent viết tài liệu, qa-reviewer | Không |
| `scripts/check_target.py` | Máy kiểm đích; mã thoát 0 / 1 / 2 | Trước mọi công cụ khác chạm CSDL | Mọi agent | Không |
| `scripts/explore.py` | Khám phá chỉ đọc của bước 1: bản sao dùng một lần, vai test, `default_transaction_read_only`, rollback, xoá bản sao | Bước 1 | test-design, test-impl | Không |
| `scripts/build_rtm.py` | RTM `qa-runs/<feature>/rtm.md` từ lần chạy chính thức hợp lệ | Sau lần chạy chính thức | orchestrator, bug-reporter | Không |
| `scripts/lib/__init__.py` | Ghi tiếng Việt ra console không phải UTF-8 | Mọi script | Script | Không |
| `scripts/lib/env.py` | Biến môi trường, tham số kết nối (không in mật khẩu), chặn đích | Mọi kết nối | Script | Tên vai, cổng mặc định |
| `scripts/lib/dbutil.py` | Kết nối, baseline (số dòng + hash nội dung mỗi bảng, dấu vân tay danh mục), dấu vân tay bảng trừ cột, tạo / xoá CSDL từ template | Script, fixture | Script | Không |
| `scripts/lib/sqlguard.py` | Gác của fixture: giao dịch ngoài, vai, `search_path`, oracle độc lập, đối chứng âm; danh sách fixture của khung | `tests/conftest.py` | Script | Thêm tên fixture rollback khi thêm bản chụp |
| `scripts/lib/record.py` | Kết cục lần chạy, mã thoát, `code_hash` | `run_tests.py`, `build_rtm.py` | Script | Không |
| `scripts/lib/gates.py` | Nhãn cổng HITL #0 → #2, file chưa commit | `run_tests.py`, `check_docs.py` | Script | Không |
| `scripts/lib/csvutil.py` | Khuôn `test-cases.csv` (19 cột), đọc CSV | `check_docs.py`, `build_rtm.py` | Script | Không |
| `scripts/lib/casebook.py` | Đọc khối `sql` của `INV-nn` trong `casebook.md`, SHA-256 của truy vấn | Fixture `neg`, `build_rtm.py` | Script | Không |
| `scripts/lib/dockerutil.py` | Lệnh `docker --context`, digest ảnh, cổng công bố của container | `load_snapshot.py`, `run_tests.py` | Script | Không |
| `scripts/lib/pytest_record.py` | Plugin pytest ghi từng test, marker, kết quả từng pha, thuộc tính do fixture ghi; kiểm fixture của khung | `run_tests.py` nạp (`-p`) | Script | Không |
| `tests/conftest.py` | Fixture `pagila`, `chinook` (giao dịch ngoài, rollback), `q`, `neg` (truy vấn từ `casebook.md`), `disposable`, `repeat`, `migrate`; chọn test theo `--feature`; `conftest.py` duy nhất | Mọi test CSDL | script-gen-sql | Fixture của bản chụp mới |
| `tests/test_constraint_example.py` | Test mẫu ràng buộc: khoá ngoại 23503, duy nhất 23505, kèm ca chứng | Bước 0, CI | script-gen-sql | Xoá khi có feature thật |
| `tests/test_reconciliation_example.py` | Test mẫu đối soát INV-01 có đối chứng âm `quantity` = 2; hàm `film_in_stock` so với oracle độc lập | Bước 0, CI | script-gen-sql | Như trên |
| `tests/test_concurrency_example.py` | Test mẫu hai kết nối trên CSDL dùng một lần: không mất cập nhật 20/20 kèm đối chứng đọc rồi ghi, `lock_timeout` 5/5 | Bước 0, CI | script-gen-sql | Như trên |
| `tests/test_migration_example.py` | Test mẫu migration lên / xuống / lên, luật cho `last_update` | Bước 0, CI | script-gen-sql | Như trên |
| `tests/unit/fakes.py` | Kết nối psycopg giả cho test đơn vị không cần CSDL | Test đơn vị | Máy | Không |
| `tests/unit/test_false_green.py` | Danh sách "xanh giả" thành test đỏ (FG-01 → FG-29, FG-39, FG-43 → FG-46, FG-49, FG-55, FG-57, FG-58): kết cục lần chạy, gác fixture, oracle, đối chứng âm, RTM | `pytest tests/unit` | Máy | Không |
| `tests/unit/test_guards_db.py` | FG-30 → FG-38, FG-58 → FG-60 trên CSDL thật: bẫy `conn.transaction()`, commit trong test, sequence, hash nội dung, template không nhận kết nối, vai, `search_path`, danh mục, superuser, khám phá chỉ đọc | `pytest tests/unit` khi có CSDL (CI: bắt buộc) | Máy | Không |
| `tests/unit/test_run_gates.py` | Cờ `--official` / `--draft`, cổng chưa điền hay sai dạng, file chưa commit, môi trường của pytest, cổng migration, container | `pytest tests/unit` | Máy | Không |
| `tests/unit/test_load_snapshot.py` | Checksum sai, dòng cần bỏ thiếu / lặp, lệnh psql, số dòng lệch, `snapshots.json` ghim | `pytest tests/unit` | Máy | Không |
| `tests/unit/test_check_sql.py` | Ca đỏ cho từng luật SQL-1 → SQL-7 và chú thích cho phép cần lý do | `pytest tests/unit` | Máy | Không |
| `tests/unit/test_check_docs.py` | Ca đỏ cho từng kiểm của `check_docs.py` | `pytest tests/unit` | Máy | Không |
| `tests/unit/test_check_target.py` | Chặn đích, danh sách sai dạng, mã thoát, không in mật khẩu | `pytest tests/unit` | Máy | Không |
| `tests/unit/test_framework.py` | `conftest.py` con, fixture định nghĩa lại thành `framework_violations`; tách câu của file khám phá | `pytest tests/unit` | Máy | Không |
| `qa-runs/example/intake.md` | Phiếu tiếp nhận của feature mẫu; nhãn `Chốt HITL #0` để trống nên lần chạy chính thức bị chặn | Bước 0 | orchestrator | Xoá thư mục khi có feature thật |
| `qa-runs/example/q-and-a.md` | Câu hỏi oracle của feature mẫu; nhãn `Chốt HITL #1` để trống | Bước 0 | orchestrator | Như trên |
| `qa-runs/example/data-plan.md` | Ba lớp dữ liệu của feature mẫu; nhãn `Chốt HITL #2` để trống | Bước 0 | orchestrator | Như trên |
| `qa-runs/example/requirement/requirement.md` | AC-1 → AC-5 của feature mẫu | RTM | test-design | Như trên |
| `qa-runs/example/test-cases.csv` | TC-001 → TC-007 theo khuôn 19 cột | RTM, `check_docs.py` | test-impl | Như trên |
| `qa-runs/example/casebook.md` | Sổ đối soát INV-01 theo khung casebook | `check_docs.py`, test đối soát | test-impl | Như trên |

## Liên hệ với thư mục khác

- Sau khi copy: file trong bảng nằm ở gốc repo đồ án; README này là `docs/qa-kit/readme-starter-database-sql.md`; tài liệu nhắc dưới đây nằm ở `docs/qa-kit/`.
- `tooling-database-sql.md`: dựng môi trường (mục 3), lệnh và hợp đồng script (mục 4), khuôn file (mục 5), việc cần chỉnh (mục 6).
- `rules-database-sql.md`: quy tắc mà script thực thi; `setup-env-database-sql.md`: phiếu môi trường, vai, bản chụp.
- Agent dùng script: script-gen-sql (test, lần chạy nháp), executor-sql (lần chạy chính thức), orchestrator (nạp bản chụp, RTM), test-design và test-impl (khám phá chỉ đọc), mọi agent viết tài liệu (máy kiểm).

## Ghi chú

- Dữ liệu mẫu không đi kèm: Pagila (PostgreSQL License, https://github.com/devrimgunduz/pagila) và Chinook (MIT, https://github.com/lerocha/chinook-database) tải lúc chạy `load_snapshot.py`, không commit (dữ liệu có địa chỉ email dạng thật).
- Ảnh `pgvector/pgvector` (PostgreSQL License) ghim digest ở `docker-compose.yml` và CI.
- Code mẫu tự viết từ tài liệu PostgreSQL 18, psycopg 3, pytest; không chép script của dự án khác.
