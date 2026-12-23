# Công cụ và cấu trúc của đồ án kiểm thử cơ sở dữ liệu bằng SQL (tooling-database-sql)

Công nghệ, cây thư mục, môi trường, lệnh, hợp đồng script, khuôn file, việc cần chỉnh và công cụ agent của code mẫu topic `database-sql`.

- **Topic nền**: không có; code mẫu Python tự đủ
- **Công cụ**: PostgreSQL 18.7 + pgvector trong Docker, Python ≥ 3.12, pytest 9.2.0, psycopg 3.3.10
- **Dữ liệu mẫu**: Pagila (DS-01), Chinook (DS-02) tải theo URL và SHA-256 ghim (phiếu [setup-env-database-sql.md](setup-env-database-sql.md))
- **Lần chạy thử**: 2026-12-23, nháp, chính thức, ca phá, ca đỏ của soát 8c (mục 4)

## Quy ước

- Lệnh, đường dẫn là của code mẫu; giá trị chỉ đúng với dữ liệu mẫu ghi "Ví dụ (Pagila)" hay "Ví dụ (Chinook)".
- Đổi hợp đồng ở mục 4, 5 (tên file đầu ra, cột CSV, khoá JSON, kết cục) là đổi số phụ của kit: sửa script, agent và máy kiểm cùng lúc.
- Số đo ở mục 4 là của lần chạy thử của topic trên một máy; chúng minh họa cách đọc, không phải ngưỡng.

## 1. Công nghệ ghim bản

| Thành phần | Bản ghim | Giấy phép | Ghi chú |
|---|---|---|---|
| CSDL | `pgvector/pgvector:1.0.0-pg18`, digest `sha256:63e9cea029fb69c2afb405eadc3e39e40d0619028d7745d203c04fd3352d3f2d` | PostgreSQL License (PostgreSQL, pgvector) | PostgreSQL 18.7 cùng gói với `postgres:18.7`; Pagila cần extension `vector`; tag `pg18` trôi nên ghim tag có số bản và digest |
| Python | ≥ 3.12 (lần thử: 3.12.10; CI: 3.12) | PSF | Script, test, máy kiểm |
| pytest | 9.2.0 | MIT | `xfail_strict`, `--strict-markers` ở `pyproject.toml` |
| psycopg (kèm `psycopg-binary`) | 3.3.10 | LGPL-3.0 | Dùng làm thư viện phụ thuộc, không sửa, không đóng gói mã |
| Gói gián tiếp | pluggy 1.7.0, iniconfig 2.3.1, packaging 26.4, Pygments 2.21.1, typing_extensions 4.16.0; trên Windows thêm colorama 0.4.6, tzdata 2026.6 | MIT, BSD, Apache-2.0, PSF | Đúng bản và hash ở `requirements-lock.txt` |
| Pagila | commit `6ea53f812254c91a602f61c0ef62beca3fa676b1` (từ bản 4.1.2), hai file SQL | PostgreSQL License | Tải, không đóng gói (DB-13) |
| Chinook | release `v1.4.5`, `Chinook_PostgreSql.sql` | MIT | Tải, không đóng gói; bỏ 3 dòng `DROP DATABASE`, `CREATE DATABASE`, `\c` |
| Docker, Docker Compose | Docker Desktop hay Docker Engine có Docker Compose | | Lần thử: Docker Desktop, context `default` |
| uv | bất kỳ bản có `uv pip compile --universal --generate-hashes` (lần sinh file khoá: 0.12.3) | MIT, Apache-2.0 | Chỉ để sinh lại `requirements-lock.txt`; cài gói dùng pip |

- Không bundle dữ liệu mẫu hay ảnh vào đồ án: chỉ ghi URL, SHA-256, tên ảnh và digest.
- pgTAP không dùng trong code mẫu (Khuyến nghị cho đồ án cần test SQL viết bằng SQL).

## 2. Cấu trúc thư mục

- **Thư mục bỏ qua**: `.venv`, `__pycache__`, `.pytest_cache`, `test-results`, `db/downloads` (môi trường ảo, cache của Python, lần chạy nháp và hồ sơ nạp, dữ liệu mẫu tải về)

```
docker-compose.yml        CSDL: ảnh ghim digest, cổng 127.0.0.1:55432, mật khẩu superuser từ biến môi trường
qa-targets.json           đích được phép postgresql://host:cổng
pyproject.toml            gói trực tiếp ghim bản, cấu hình pytest (pythonpath scripts, db; marker)
requirements-lock.txt     mọi gói, đúng bản, có hash
db/
  snapshots.json          bản chụp DS-xx: URL + SHA-256, dòng cần bỏ, số dòng mỗi bảng
  load_snapshot.py        tải, kiểm, nạp, cấp quyền, đánh dấu template
  prep_<dataset>.sql      việc sau nạp của từng bản chụp
  migrations/NNN_<tên>.up.sql  NNN_<tên>.down.sql
  downloads/<dataset>/    file tải về (không commit)
scripts/
  run_tests.py  migrate.py  explore.py  check_sql.py  check_docs.py  check_target.py  build_rtm.py
  lib/env.py  dbutil.py  sqlguard.py  record.py  gates.py  csvutil.py  casebook.py  dockerutil.py  pytest_record.py
tests/
  conftest.py             fixture pagila, chinook, q, neg, disposable, repeat, migrate (chỉ file này định nghĩa)
  test_*_example.py       test mẫu của feature example
  unit/                   test đơn vị của script (test_false_green.py, test_guards_db.py …)
qa-runs/<feature>/
  intake.md  q-and-a.md  data-plan.md  casebook.md  test-cases.csv  requirement/requirement.md  defects.md
  rtm.md (sinh)  run-results/run-<UTC>.json  run-<UTC>.log
test-results/db-draft/<feature>/run-<UTC>.*   lần chạy nháp (không commit)
test-results/snapshots/<dataset>.json          hồ sơ nạp: số dòng, hash nội dung từng bảng (không commit)
test-results/explore/<UTC>-<file>.md           kết quả khám phá chỉ đọc của bước 1 (không commit)
```

- Code mẫu không chép file từ topic khác: khuôn 16 cột đầu của `test-cases.csv` lấy từ `tooling-web-api-playwright.md` mục 5 (chỉ khuôn, không có code Playwright).

## 3. Dựng môi trường

Biến môi trường. Mật khẩu chỉ gõ ở dòng lệnh (hay CI đặt); script Python chỉ đọc biến môi trường, không đọc `.env`. File `.env` không commit chỉ có tác dụng với `docker compose`. Không file nào của đồ án chứa mật khẩu.

| Biến | Mặc định | Dùng để |
|---|---|---|
| `QA_DB_ADMIN_PASSWORD` | không có, bắt buộc | Mật khẩu vai `postgres`: compose (lúc khởi tạo), `load_snapshot.py`, `migrate.py`; `run_tests.py` giữ, không chuyển cho pytest |
| `QA_DB_TEST_PASSWORD` | không có, bắt buộc | Mật khẩu vai `qa_test`: `load_snapshot.py` tạo / đổi vai, fixture và `run_tests.py` kết nối |
| `QA_DB_HOST`, `QA_DB_PORT` | `127.0.0.1`, `55432` | Địa chỉ CSDL; phải có trong `qa-targets.json` |
| `QA_DB_CONTAINER` | `qa-db` | Container chạy `psql` của lần nạp (`docker exec`), digest ảnh của lần chạy |
| `QA_DOCKER_CONTEXT` | `default` | Docker context mọi lệnh `docker` của script dùng (`--context`) |
| `QA_MIGRATE_ADDR`, `QA_MIGRATE_TOKEN` | do `run_tests.py` đặt | Địa chỉ `127.0.0.1` và mã một lần cho fixture `migrate` |
| `QA_RUN_DB_<DATASET>` | do `run_tests.py` đặt | Tên bản sao của lần chạy cho fixture (vd `QA_RUN_DB_PAGILA`) |
| `QA_REQUIRE_DB` | trống | `1`: test đơn vị cần CSDL hỏng thay vì bỏ qua khi thiếu mật khẩu (CI đặt) |

Ba vai: `postgres` (superuser mặc định của ảnh, giữ đúng tên vì Pagila gán chủ mọi đối tượng cho vai này; nạp bản chụp, chạy migration), `qa_test` (`LOGIN`, `CREATEDB`, không superuser; chạy test, sao template, là chủ bản sao). Ví dụ (Pagila).

```bash
export QA_DB_ADMIN_PASSWORD=<mật khẩu cục bộ> QA_DB_TEST_PASSWORD=<mật khẩu cục bộ>
python -m venv .venv
source .venv/Scripts/activate          # Linux, macOS: source .venv/bin/activate
python -m pip install --require-hashes -r requirements-lock.txt
docker --context default compose up -d --wait   # healthy sau khoảng 10 s
python db/load_snapshot.py             # tải lần đầu; nạp Pagila khoảng 18 s gồm tải, Chinook khoảng 4 s
python scripts/check_target.py postgresql://127.0.0.1:55432
QA_REQUIRE_DB=1 python -m pytest tests/unit   # gồm gác trên CSDL thật
python scripts/run_tests.py example --draft
```

- `load_snapshot.py` nạp mỗi bản chụp vào một CSDL cùng tên rồi đánh dấu `IS_TEMPLATE true`, `ALLOW_CONNECTIONS false`: không ai giữ kết nối tới template (một kết nối mở làm `CREATE DATABASE … TEMPLATE` lỗi `55006` sau khoảng 5 s), `qa_test` vẫn sao được.
- Nạp lại khi đổi bản chụp, khi dựng container mới, hay khi lần chạy báo `invalid-dirty-template`; sao từ template mất 0,1–0,25 s, nạp lại đủ mất vài giây.
- Mọi lệnh `python` của mục này chạy trong `.venv` đã kích hoạt; chưa kích hoạt thì gọi thẳng `.venv/Scripts/python` (Linux, macOS: `.venv/bin/python`), không thì báo `ModuleNotFoundError: psycopg`.
- Docker có nhiều context: script luôn gọi `docker --context <QA_DOCKER_CONTEXT>` (mặc định `default`), không theo context hiện tại của máy; lệnh gõ tay cũng ghi `--context default`. Trước `docker exec` của lần nạp và trước lần chính thức, script kiểm container chạy digest ghim và mở 5432 ở đúng `QA_DB_HOST:QA_DB_PORT` (DB-14).
- Script gọi Docker không qua shell nên Git Bash không đổi đường dẫn; lệnh `docker` gõ tay có đường dẫn trong container đặt `MSYS_NO_PATHCONV=1`.
- Console Windows không UTF-8: script tự ghi UTF-8; lệnh Python gõ tay in tiếng Việt đặt `PYTHONIOENCODING=utf-8`.
- Dọn sau đợt chạy: `docker --context default compose down -v --remove-orphans` (xoá container và volume; ảnh giữ lại), xoá `db/downloads/` khi không cần tải lại.
- CI (`.github/workflows/checks.yml`): PostgreSQL là service của job, cùng ảnh và digest, cổng `55432`. Service khởi động với `trust`; bước đầu đặt mật khẩu ngẫu nhiên (che trong log) cho `postgres`, đổi kết nối TCP sang `scram-sha-256`, nên test không có đường superuser nào như ở máy. `QA_DB_CONTAINER` lấy id của service.
- CI chạy nháp mọi feature của `qa-runs/`, sinh lại `rtm.md` của mọi feature có `run-results/` và đỏ khi khác bản đã commit. CI không chạy lần chính thức: CI không có cổng người duyệt, lần chính thức chỉ chạy ở máy sau HITL #2 (DB-06).

## 4. Lệnh và hợp đồng script

| Việc | Lệnh | Ai chạy |
|---|---|---|
| Cài gói, test đơn vị | `python -m pip install --require-hashes -r requirements-lock.txt`, `python -m pytest tests/unit` | mọi agent sửa code |
| Nạp bản chụp | `python db/load_snapshot.py [dataset …]` | orchestrator, bước 0 và khi đổi bản chụp |
| Khám phá chỉ đọc (bước 1) | `python scripts/explore.py <dataset> <file.sql>` | test-design, test-impl |
| Máy kiểm test CSDL | `python scripts/check_sql.py [file …]` | script-gen-sql, qa-reviewer; `run_tests.py` tự gọi |
| Máy kiểm tài liệu | `python scripts/check_docs.py [feature]` (không tham số: mọi feature và tài liệu cấp repo) | mọi agent viết tài liệu, qa-reviewer |
| Kiểm đích trước công cụ khác | `python scripts/check_target.py postgresql://host:cổng [...]` | mọi agent, trước `psql` hay công cụ CSDL khác |
| Lần chạy nháp | `python scripts/run_tests.py <feature> --draft [--keep]` | script-gen-sql |
| Lần chạy chính thức | `python scripts/run_tests.py <feature> --official` | chỉ executor-sql, sau HITL #2 |
| Migration thử tay | `python scripts/migrate.py up\|down --db=<bản sao> [--to=N]` (bản sao của `--draft --keep`) | script-gen-sql |
| RTM | `python scripts/build_rtm.py <feature>` | orchestrator, sau lần chạy chính thức |
| Sinh lại file khoá | `uv pip compile pyproject.toml --universal --generate-hashes --python-version 3.12 --no-header -o requirements-lock.txt` | người dựng dự án, khi đổi gói |

**`db/load_snapshot.py`** (mỗi bản chụp của `db/snapshots.json`; lỗi nào cũng dừng, mã thoát 1):

- Tải từng file vào `db/downloads/<dataset>/` (có sẵn thì dùng lại), kiểm SHA-256 với bản ghim; sai thì xoá file và dừng.
- Bỏ đúng các dòng ở `strip_lines` (mỗi dòng phải có đúng một lần); tạo hay đổi mật khẩu vai `qa_test`; xoá CSDL cũ (bỏ cờ template trước), tạo lại thuộc `postgres`.
- Đẩy từng file vào `psql -X -q -v ON_ERROR_STOP=1 -U postgres` trong container và kiểm mã thoát: không có `ON_ERROR_STOP` thì psql chạy tiếp sau lỗi và CSDL thiếu bảng trông như đã xong.
- Chạy `db/prep_<dataset>.sql` (gỡ `CREATE` trên `public`, quyền của `qa_test`, `REFRESH MATERIALIZED VIEW`); so số dòng mọi bảng với `row_counts` ghim; đánh dấu template không nhận kết nối.
- Trước mọi việc: container (context `QA_DOCKER_CONTEXT`) chạy digest ghim, mở 5432 ở `QA_DB_HOST:QA_DB_PORT`; sai thì dừng.
- Ghi `test-results/snapshots/<dataset>.json`: checksum, số dòng, hash nội dung từng bảng, dấu vân tay danh mục, phiên bản máy chủ, thời gian. Hồ sơ cũ thiếu dấu vân tay danh mục thì nạp lại.

**`scripts/explore.py`** (bước 1, mã thoát 0 xong, 1 lỗi SQL, 2 đầu vào sai):

- Sao template thành `qa_tmp_explore_<ngẫu nhiên>` bằng vai `qa_test`, kết nối `qa_test` (kiểm đích), đặt `default_transaction_read_only = on`, `statement_timeout` 60 s.
- Chạy từng câu của file SQL thuần (tách ở `;` cuối dòng), rollback, xoá bản sao kể cả khi lỗi; câu ghi lỗi `25006`.
- Kết quả ra `test-results/explore/<UTC>-<file>.md` (không commit), tối đa 50 dòng mỗi câu (`--max-rows`).

**`tests/conftest.py`** (gác ở `scripts/lib/sqlguard.py`):

- `pagila`, `chinook`: kết nối `qa_test` tới bản sao của lần chạy; trước test kiểm không superuser, `search_path` có `public`, chạy lệnh đầu để mở giao dịch ngoài, kiểm trạng thái `INTRANS`, ghi `txid_current()`; sau test kiểm vẫn đúng giao dịch đó (test commit hay rollback giữa chừng thì lỗi teardown), rồi rollback.
- `with conn.transaction()` trong test chỉ là savepoint nhờ giao dịch ngoài; không có giao dịch ngoài, psycopg commit lúc ra khối (LDB-01).
- `q.sut()` chạy SQL đang test, `q.oracle()` chạy kỳ vọng độc lập; oracle trùng câu SQL đang test hay gọi đối tượng của marker `sut` thì lỗi; test mang `sut` không gọi đủ `q.sut` và `q.oracle` thì lỗi teardown (DB-19).
- `neg(conn, "INV-nn", câu phá, tham số phá)`: fixture đọc truy vấn vi phạm từ khối `sql` của `INV-nn` trong `casebook.md` của feature, không nhận truy vấn từ test. Truy vấn phải trả 0 dòng trên dữ liệu, ≥ 1 dòng sau câu phá trong savepoint, 0 dòng sau rollback. Mã phải có trong marker `invariant` của test (DB-03).
- `neg` ghi vào hồ sơ: mã bất biến, SHA-256 của truy vấn đã chuẩn hoá, số dòng ba lần chạy. RTM so SHA-256 đó với khối `sql` hiện tại của `casebook.md`.
- `disposable(template)`: CSDL `qa_tmp_<ngẫu nhiên>` sao từ template cho test cần commit (đồng thời, migration), xoá cuối test; `repeat(x, n, mô tả)` ghi x/N (DB-06).
- `migrate(hướng, CSDL)`: nhờ `run_tests.py` chạy `migrate.py` trên CSDL dùng một lần; tiến trình pytest không giữ mật khẩu vai migration.
- Thuộc tính của hồ sơ (`negative_control`, `x_of_n`) chỉ do fixture ghi qua `lib/pytest_record.py`; giá trị test tự ghi bằng `record_property` không được tính (liệt kê ở `ignored_properties`).
- Chỉ `tests/conftest.py` định nghĩa các fixture này; plugin kiểm lúc thu thập test, thấy `conftest.py` khác hay fixture định nghĩa lại thì lần chạy là `run-error`.
- Marker của test CSDL: `feature(<feature>)` (thường là `pytestmark` của file), `tc("TC-xxx")`, `invariant("INV-nn")`, `sut("schema.tên")`.

**`scripts/run_tests.py`**:

- Cờ bắt buộc, đúng một trong hai: `--official` (ghi `qa-runs/<feature>/run-results/`) hay `--draft` (ghi `test-results/db-draft/<feature>/`); `--keep` chỉ cho lần nháp, giữ bản sao để xem.
- Dừng trước khi đụng CSDL (mã thoát 2): thiếu `qa-runs/<feature>/`; `check_sql.py` có lỗi; máy chủ ngoài `qa-targets.json`; template chưa nạp.
- Với `--official` dừng thêm khi: nhãn cổng chưa điền đúng dạng (mục 5); file quyết định lần chạy chưa commit; container sai digest hay sai cổng; thiếu hồ sơ nạp.
- File quyết định lần chạy: `tests/`, `scripts/`, `db/`, `pyproject.toml`, `requirements-lock.txt`, `docker-compose.yml`, `qa-targets.json`; của feature: `requirement/requirement.md`, `test-cases.csv`, `casebook.md` và ba file cổng.
- Thứ tự: sao mỗi template thành `qa_run_<UTC>_<dataset>`; baseline; pytest các test mang `feature(<feature>)` bằng vai test, plugin `lib.pytest_record` ghi từng test; baseline lại; liệt kê CSDL thừa; xoá bản sao.
- Baseline: số dòng và hash nội dung mọi bảng của mọi schema người dùng (không gồm giá trị sequence), cộng mục `#catalog`: dấu vân tay danh mục (schema, bảng, view, sequence, cột, function, trigger, ràng buộc, kiểu, quyền, chủ sở hữu).
- Môi trường của pytest đã lọc: không có `QA_DB_ADMIN_PASSWORD` và biến `PG*`, `PGPASSFILE` trỏ file rỗng; test không mở được kết nối superuser.
- Migration của test: `run_tests.py` nghe ở `127.0.0.1` (cổng ngẫu nhiên, mã một lần), tự chạy `migrate.py`, chỉ trên CSDL dùng một lần (`qa_tmp_…`) đang có; ghi vào khoá `migrations` của hồ sơ.
- Kết cục (`outcome`), xét theo thứ tự, và mã thoát:

| Kết cục | Khi nào | Mã thoát | Hợp lệ |
|---|---|---|---|
| `run-error` | pytest thoát 2–5, không test nào chạy, số test thu khác số test báo, lỗi ở setup / teardown (gồm gác của fixture), test không có mã TC, khung bị thay, mã thoát không khớp kết quả, thiếu báo cáo hay baseline | 3 | Không |
| `invalid-dirty-template` | Bản sao mới khác số dòng ghim ở `snapshots.json` hay khác hash nội dung của hồ sơ nạp | 3 | Không |
| `invalid-leak` | Baseline sau khác trước (số dòng, nội dung, bảng mới, đối tượng mới ở danh mục), hay còn CSDL mới tạo trong lần chạy | 3 | Không |
| `failed` | Có test hỏng (xpassed tính hỏng) | 1 | Có |
| `incomplete` | Có test skipped hay xfailed: không bao giờ là đạt | 1 | Có |
| `passed` | Mọi test đạt, lần chạy hợp lệ | 0 | Có |

- Ra: `run-<UTC>.json` (khuôn ở mục 5), `run-<UTC>.log` (đầu ra của pytest), một dòng tóm tắt có x/N của test đồng thời.

**Danh sách "xanh giả"** (pipeline mục 6.2; mỗi dòng có ca đỏ trong `tests/unit/`, mã FG chỉ dùng trong test đơn vị):

| Cách báo đạt sai | Ca đỏ | Lần thử |
|---|---|---|
| `conn.transaction()` không có giao dịch ngoài commit | FG-15, FG-30, FG-31 | Ca A2: fixture không chạy lệnh nào trước test, test chèn trong `transaction()`: 8/8 test passed nhưng `invalid-leak` ở `public.rental`, mã thoát 3 |
| Test commit trên kết nối của fixture (kể cả qua bí danh hay `execute("commit")`) | FG-16, FG-17, FG-32, SQL-6 | Ca C: `run-error`, lỗi teardown, baseline lệch |
| Test ghi bằng kết nối riêng | FG-08, FG-09, FG-34 | Ca B: `invalid-leak` ở `public.film`, mã thoát 3 |
| Template bẩn (thêm dòng; sửa dòng giữ số dòng) | FG-11, FG-11b | Ca D1 thêm một dòng `genre` vào template: `invalid-dirty-template` (1 bảng lệch số dòng); ca D2 sửa một dòng, giữ số dòng: `invalid-dirty-template` (khác hash nội dung lúc nạp ở `public.genre`) |
| CSDL tạo trong test không xoá | FG-12 | Ca E: test tạo CSDL tên tự đặt, không xoá: 8/8 passed nhưng `invalid-leak`, mã thoát 3 |
| Không test nào chạy, pytest dừng giữa chừng, số test thu khác số báo | FG-01 → FG-04 | |
| Test skipped, xfailed, xpassed | FG-05, FG-06, FG-29 | |
| Lỗi setup / teardown khi phần thân đạt | FG-07 | Ca C |
| Test không có mã TC | FG-13, SQL-5 | |
| So sequence | FG-14, FG-33 (sequence tăng sau rollback, baseline vẫn bằng) | |
| Superuser, `search_path` không có `public` | FG-18, FG-19, FG-37, FG-38, SQL-2 | |
| Superuser từ test qua mật khẩu quản trị trong môi trường | FG-48, FG-59, SQL-2 | Ca đỏ 8c: test gọi `conn_params(ADMIN…)`: `EnvError`, TC `Failed` |
| Oracle trùng SQL hay gọi đối tượng đang test | FG-20, FG-21, FG-57, SQL-1 | Ca đỏ 8c: kỳ vọng bằng `execute` cùng SQL: lỗi teardown, `run-error` |
| Bất biến không có đối chứng âm, đối chứng âm không đỏ, đối chứng âm ngoài giao dịch | FG-22, FG-23, FG-28, SQL-3 | |
| Đối chứng âm không gắn truy vấn bất biến, tự ghi, fixture bị thay | FG-45, FG-49, FG-55, FG-56, SQL-3, SQL-7 | Ca đỏ 8c: `neg("select 1")` → `Failed`; tự ghi, `conftest.py` con → mã thoát 2 |
| Bất biến chỉ ở CSV, marker của test khác CSV | FG-44 | Ca đỏ 8c: TC `Chưa đủ bằng chứng` |
| Nhiều test một TC, lần chạy lại cùng code che lần hỏng | FG-43, FG-46 | Ca đỏ 8c: `Failed 1/2`; `Failed 0/1 → Passed 1/1` |
| Schema, function, view tạo trên bản sao | FG-58 | Ca đỏ 8c: `invalid-leak` ở `#catalog` |
| Khám phá bước 1 ghi dữ liệu hay để lại CSDL | FG-60 | Câu `delete` lỗi `25006`, bản sao đã xoá |
| Kết quả của lần chạy lỗi, không hợp lệ, nháp, code cũ vào RTM | FG-24 → FG-27 | |
| Cổng chưa điền, file chưa commit, cờ chế độ sai | FG-40 → FG-42, FG-47 | Từ chối thật: thiếu nhãn, `chưa duyệt`, file cổng chưa commit; mã thoát 2 |
| Container khác của context khác, cổng khác | FG-52, FG-54 | |
| Checksum sai, dòng cần bỏ thiếu, psql không dừng ở lỗi, số dòng lệch | FG-50 → FG-53 | |
| x/N ghi lặp theo pha của pytest; file ghi CRLF trên Windows | FG-39, FG-39b | Lỗi thật của lần thử đầu, đã sửa |

**`scripts/check_sql.py`** (mỗi luật có ca đỏ trong `tests/unit/test_check_sql.py`; mã thoát 1 khi có lỗi; quét `tests/**/*.py` trừ `tests/unit/`):

- `SQL-1` test mang marker `sut`: phải gọi `q.sut` và `q.oracle`; SQL của hai lời gọi là chuỗi hay tên gán chuỗi một lần (không chứng minh được thì lỗi); oracle không lặp SQL của `q.sut`, không gọi đối tượng `sut`.
- `SQL-1` (tiếp): SQL có tên đối tượng `sut` chỉ được làm truy vấn của `q.sut`, kể cả trong hàm phụ cùng file test gọi; ngoài `q.sut`, `q.oracle` chỉ chạy lệnh ghi (DML), không chạy truy vấn đọc.
- `SQL-2` superuser trong test: biến mật khẩu quản trị, `connect_admin`, `conn_params`, `psycopg.connect`, vai `postgres` hay `admin`, `SET ROLE`, `SET SESSION AUTHORIZATION`; áp cả `conftest.py`.
- `SQL-3` mỗi mã của marker `invariant` cần `neg(conn, "INV-nn", …)` là câu lệnh của thân test (không nằm dưới `if`, `for`, `while`, `try`); `neg` với mã ngoài marker cũng lỗi.
- `SQL-4` SQL ghép từ dữ liệu: f-string, `+`, `%`, `str.format` trên chuỗi SQL hay trên tên đã gán chuỗi SQL; tên bảng, cột động dùng `psycopg.sql`.
- `SQL-5` test thiếu marker `feature` hay `tc`; `SQL-6` `commit`, `rollback`, `autocommit` hay `execute("commit")` trên fixture rollback.
- `SQL-7` khung: `conftest.py` khác `tests/conftest.py`; ngoài file đó: định nghĩa fixture của khung, `record_property`, `user_properties`, `stash`, `monkeypatch`, `pytest_plugins`, `sys.modules`, import `sqlguard`, `pytest_record`, `casebook`, `conftest`, `importlib`, `__import__`.
- Dòng mang `# check-sql: allow SQL-n: <lý do>` được bỏ qua; thiếu lý do thì không tính; `SQL-7` không có ngoại lệ.
- Giới hạn: máy kiểm đọc từng file; SQL dựng ở module khác hay hàm phụ import từ module khác nằm ngoài tầm. Gác lúc chạy (`q.check_used`, `neg` đọc `casebook.md`, plugin kiểm fixture) và baseline bắt phần lớn; phần còn lại qa-reviewer từ chối khi soát code test (CK-DB-01, CK-DB-05).

**`scripts/migrate.py`**:

- File `db/migrations/NNN_<tên>.up.sql` và `.down.sql` (thiếu một trong hai thì dừng); chạy bằng `postgres` trên bản sao (`--db` bắt buộc, từ chối tên template); bảng `public.qa_schema_version` (vai test chỉ đọc).
- `up` áp mọi phiên bản chưa áp (hay tới `--to`), `down` gỡ phiên bản mới nhất (hay về `--to`); mỗi phiên bản một giao dịch, `lock_timeout` 5 s; mã thoát 0 / 1 lỗi migration / 2 đầu vào sai.
- Test gọi migration qua fixture `migrate`, không gọi `migrate.py` trực tiếp (pytest không có mật khẩu vai `postgres`).

- Luật `last_update` (DB-07): backfill bằng `UPDATE` kích trigger `last_updated`, nên sau `down` mọi dòng `rental` có `last_update` mới; test mẫu so dấu vân tay bảng không có cột đó (phải bằng trước) và có cột đó (phải khác, đúng mọi dòng đổi), ghi ngoại lệ ở `data-plan.md`.

**`scripts/build_rtm.py`**: đọc `requirement/requirement.md` (AC-n), `test-cases.csv`, `casebook.md`, `run-results/run-*.json`; chỉ lần chạy chính thức hợp lệ (`passed`, `failed`, `incomplete`).

- Mỗi test: `Passed` khi đạt và, nếu TC có bất biến ở cột `invariant` của CSV (nguồn chuẩn), marker của test bằng cột đó và có bản ghi `negative_control` của `neg` cho từng mã (0 / ≥ 1 / 0 dòng, SHA-256 khớp `casebook.md`); thiếu thì `Chưa đủ bằng chứng`.
- Mỗi TC: mọi test của TC trong mọi lần chạy chính thức hợp lệ của `code_hash` hiện tại, xấu nhất thắng: `Failed` > `Lỗi chạy` > `Failed (xfail)` > `Skipped` > `Chưa đủ bằng chứng` > `Passed`. Cột "Test đạt" ghi x/N số test.
- Từ hai lần chạy cùng code: cột "Ghi chú" liệt kê từng lần (vd `Failed 0/1 → Passed 1/1`); chạy lại không che lần hỏng; x/N cộng dồn. Chỉ có kết quả của code cũ: `Hết hiệu lực`; không có: `Chưa chạy`.
- AC `Đạt` khi có TC và mọi TC `Passed`; cảnh báo TC `automatable` chưa có kết quả.

**`scripts/check_docs.py`** (mã thoát 1 khi có lỗi):

- 1 CRLF; 2 link tương đối; 3 dòng tiêu đề `test-cases.csv` đúng khuôn, không dòng dài hơn.
- 4 mã `TC-xxx`, `linked_ac` có trong requirement, `invariant` có trong `casebook.md`, `data_layer` thuộc `snapshot`, `transaction`, `disposable` (ba lớp của DB-18).
- 5 mỗi mục `## INV-nn.` của `casebook.md` có nhãn Nguồn, Đối tượng, Trạng thái, TC, khối `sql` và đối chứng âm.
- 6 có lần chạy chính thức thì ba nhãn cổng đã điền; 7 email, đường dẫn máy; 8 kết quả không có mật khẩu, `mode` là `official`.
- 11 chữ hẹn theo bước (cảnh báo; cùng biểu thức với máy kiểm của kit).

**Lần chạy thử của topic** (2026-12-23, một máy Windows 11, Docker Desktop, bản copy mới qua `kickoff-copy.mjs`):

| Lần chạy | Kết quả |
|---|---|
| Cài gói, test đơn vị | `pip install --require-hashes` đúng bản; trước khi có code: 7 file test lỗi thu thập (đỏ); sau: 100 passed, 1 skipped (gác CSDL khi chưa có mật khẩu); với CSDL (`QA_REQUIRE_DB=1`): 105 passed |
| Nạp | Pagila 16 bảng, 122 209 dòng, 17,96 s gồm tải; Chinook 11 bảng, 15 607 dòng, 3,57 s; khớp số dòng ghim |
| Nháp `example` | `passed`, 7/7, 23,7 s; TC-005 20/20 không mất cập nhật và đối chứng đọc rồi ghi mất cập nhật 20/20; TC-006 5/5 `55P03` |
| Chính thức `example` | Từ chối khi ba nhãn cổng trống (mã thoát 2), từ chối khi file cổng chưa commit (mã thoát 2); sau commit: `passed`, 7/7, 32 s, commit ghi lại, `dirty` false, digest ảnh khớp compose |
| RTM | 5/5 AC `Đạt`, 7 TC `Passed` từ lần chạy chính thức |
| Sau vòng sửa 8c | Test đơn vị 147 passed, 1 skipped; với CSDL 161 passed; nháp `example` `passed` 7/7; ca đỏ của lượt soát đều bị bắt (bảng "xanh giả" ở trên) |
| Ca phá A2, B, C, D1, D2, E | `invalid-leak`, `invalid-leak`, `run-error`, `invalid-dirty-template`, `invalid-dirty-template`, `invalid-leak`; mọi lần mã thoát 3 dù mọi test khác đạt |
| Nạp lại có hash nội dung | Pagila 6,88 s, Chinook 2,01 s (file đã tải); lần chính thức cuối `passed`, 7/7, mã thoát 0 |

## 5. Khuôn file

**`test-cases.csv`** (19 cột: 16 cột của khuôn chung, thêm `object`, `data_layer`, `invariant`; một định nghĩa ở `scripts/lib/csvutil.py`, `check_docs.py` kiểm, `build_rtm.py` đọc):

```
tc_id,viewpoint_id,title,preconditions,steps,expected_result,test_data_ref,priority,type,technique,automation_feasibility,linked_ac,tags,status,notes,screen,object,data_layer,invariant
TC-003,,"Tổng hoá đơn bằng tổng các dòng","Bản sao của lần chạy, giao dịch ngoài","1. Chạy truy vấn INV-01; 2. Đối chứng âm: quantity = 2, chạy lại, rollback savepoint","Bước 1: 0 dòng; bước 2: đúng hoá đơn của dòng đã sửa",DS-02,high,data,Error Guessing,automatable,AC-2,reconciliation,approved,"",,public.invoice;public.invoice_line,transaction,INV-01
```

- 16 cột đầu theo nghĩa ở khuôn chung của topic web (`viewpoint_id`, `screen` để trống khi không dùng); nhiều giá trị trong một ô ngăn bằng `;`.
- `object`: đối tượng CSDL `schema.tên` (bảng, view, function, trigger, migration); `invariant`: mã `INV-nn` của `casebook.md` hay trống; cột này là nguồn chuẩn của RTM, marker `invariant` của test phải bằng nó.
- `data_layer`: lớp dữ liệu của DB-18: `snapshot` (chỉ đọc bản sao), `transaction` (ghi trong giao dịch rollback), `disposable` (CSDL dùng một lần, test cần commit).

**`casebook.md`**: khung ở [template-casebook-database-sql.md](template-casebook-database-sql.md); `check_docs.py` kiểm mục `## INV-nn.` như mục 4.

**Nhãn cổng** (`run_tests.py --official` và `check_docs.py` dùng chung `scripts/lib/gates.py`): `- **Chốt HITL #0**:` ở `intake.md`, `- **Chốt HITL #1**:` ở `q-and-a.md`, `- **Chốt HITL #2**:` ở `data-plan.md`.

- Giá trị đã điền có dạng `YYYY-MM-DD, <người duyệt>` (ngày có thật, tên hay vai), vd `2026-12-23, trưởng nhóm QA`.
- Không tính: còn `<…>`, thiếu ngày, chữ như `chưa`, `không`, `TBD`.

**`db/snapshots.json`** (mỗi bản chụp một khoá; `url` và `sha256` cùng một dòng):

```
{ "datasets": { "<dataset>": {
    "id": "DS-xx", "source": "<tên, bản, commit>", "license": "<giấy phép>",
    "files": [ { "name": "<file>.sql", "bytes": 0, "url": "https://<URL ghim theo commit hay release>", "sha256": "<64 ký tự hex>" } ],
    "strip_lines": ["<dòng cần bỏ, đúng từng ký tự>"], "prep": "db/prep_<dataset>.sql",
    "row_counts": { "public.<bảng>": 0 } } } }
```

**`run-results/run-<UTC>.json`** (do `run_tests.py` ghi; rút gọn; số của lần chính thức trong lần thử):

```
{
  "run_id": "run-20261223T082946Z", "mode": "official", "feature": "example", "started_at": "…", "finished_at": "…",
  "commit": "daa886c", "dirty": false, "uncommitted": [], "code_hash": "…",
  "image": { "pinned": "pgvector/pgvector@sha256:63e9…", "container": "qa-db", "image_id": "sha256:63e9…", "repo_digests": ["…"] },
  "server": { "server_version": "18.7 (Debian 18.7-1.pgdg13+5)" }, "versions": { "python": "3.12.10", "psycopg": "3.3.10", "pytest": "9.2.0" },
  "datasets": { "pagila": { "id": "DS-01", "files": [{ "name": "pagila-schema.sql", "sha256": "071e…" }], "run_db": "qa_run_20261223t082946z_pagila", "kept": false } },
  "baseline_before": { "pagila": { "public.rental": { "rows": 51805, "hash": "…" } } }, "baseline_after": {}, "baseline_diff": {},
  "leftover_disposable": [], "migrations": ["migrate up qa_tmp_…: 1 phiên bản"], "collected": 7, "pytest_exit": 0,
  "results": { "passed": 7, "failed": 0, "skipped": 0, "xfailed": 0, "xpassed": 0, "error": 0 },
  "tests": [{ "nodeid": "tests/test_concurrency_example.py::test_two_concurrent_increments_lose_no_update", "tc": ["TC-005"], "invariant": [], "sut": [],
              "outcome": "passed", "phases": { "setup": "passed", "call": "passed", "teardown": "passed" }, "duration_s": 6.1,
              "properties": { "x_of_n": [{ "x": 20, "n": 20, "what": "tăng đồng thời không mất cập nhật" }] }, "ignored_properties": [], "message": null }],
  "repeats": [{ "nodeid": "…", "x": 20, "n": 20, "what": "…" }],
  "outcome": "passed", "valid": true, "reasons": [], "exit_code": 0
}
```

- Không có mật khẩu hay URL kết nối có mật khẩu (`check_docs.py` kiểm 8); `leftover_disposable` liệt kê mọi CSDL tạo trong lần chạy mà chưa xoá, tên nào cũng tính.

## 6. Code mẫu: việc cần chỉnh khi dùng CSDL khác

- **Tên hệ thống cũ**: không có (dữ liệu mẫu Pagila, Chinook là dữ liệu của topic; giá trị riêng gom ở các file dưới)

| File | Chỉnh gì | Vì sao |
|---|---|---|
| `qa-targets.json` | Đích đã duyệt ở HITL #0 dạng `postgresql://host:cổng` | Mọi kết nối của script và fixture kiểm danh sách này (C-47, DB-14) |
| `docker-compose.yml` | Ảnh và digest của hệ CSDL, cổng chỉ `127.0.0.1`, tên superuser mà bản chụp cần | Môi trường lặp lại được (DB-01) |
| `db/snapshots.json`, `db/prep_<dataset>.sql` | Bản chụp mới: URL ghim, SHA-256, dòng cần bỏ, số dòng; quyền của vai test, việc sau nạp | Bản chụp kiểm được (DB-13, DB-15) |
| `scripts/lib/sqlguard.py` (`ROLLBACK_FIXTURES`), `tests/conftest.py` | Một fixture rollback mỗi bản chụp, cùng tên dataset | `check_sql.py` SQL-6, SQL-7 và fixture dùng cùng danh sách |
| `scripts/lib/env.py` | Tên vai test, cổng mặc định | Giá trị riêng ở một chỗ |
| `scripts/migrate.py` (`TEMPLATES`), `db/migrations/` | Tên template không được migrate; migration của đồ án | Template giữ nguyên bản chụp |
| `tests/test_*_example.py`, `qa-runs/example/`, `db/migrations/001_*` | Xoá khi feature thật có test; giữ tới khi bước 0 xong (smoke của bước 0 là `run_tests.py example --draft`) | Test mẫu chứng minh môi trường và gác, không thuộc feature nào |
| `.github/workflows/checks.yml` | Không chỉnh feature: CI chạy nháp mọi thư mục của `qa-runs/` | CI chạy test thật trên CSDL của đồ án |
| Còn lại (`run_tests.py`, máy kiểm, `lib/record.py`, `lib/gates.py`, `lib/pytest_record.py`, test đơn vị) | Không chỉnh | Máy kiểm của quy tắc |

- Hệ CSDL khác PostgreSQL: `load_snapshot.py` (lệnh nạp trong container, template), `lib/dbutil.py` (danh mục hệ thống, `CREATE DATABASE … TEMPLATE`, hash nội dung) và gác `txid_current()` của `lib/sqlguard.py` phải viết lại; đây là việc của một topic mới, không phải chỉnh ở bước 0.
- Phải tự tạo cho mỗi feature: `qa-runs/<feature>/intake.md`, `q-and-a.md`, `data-plan.md`, `casebook.md` (khi có bất biến), `test-cases.csv`, `requirement/requirement.md`.

## 7. Bảng công cụ của agent

Topic không có `mcp-database-sql.md`: không agent nào dùng công cụ MCP hay trình duyệt; agent làm việc bằng công cụ tệp và lệnh ở mục 4.

| Agent | Công cụ MCP | Dùng để |
|---|---|---|
| intake | Không có | Phiếu tiếp nhận, danh sách đích, không kết nối CSDL trước HITL #0 |
| test-design | Không có | Bất biến, AC, câu hỏi oracle từ tài liệu và dữ liệu đã đọc |
| test-impl | Không có | `test-cases.csv`, `data-plan.md`, truy vấn và đối chứng âm của `casebook.md` |
| script-gen-sql | Không có | Viết test pytest, `check_sql.py`, lần chạy nháp `--draft`, migration |
| executor-sql | Không có | Lần chạy chính thức `--official`; báo orchestrator khi cần nạp lại bản chụp |
| bug-reporter | Không có | Bug từ `run-<UTC>.json` kèm SQL tái hiện trên bản chụp |
| qa-reviewer | Không có | Soát theo `CK-DB`, chạy máy kiểm |
| project-manager | Không có | Tiến độ, bảng phủ, báo cáo |

- Dòng `tools:` của agent không đổi lúc copy (lớp công cụ của topic rỗng); kiểm bằng `node tools/check-kit.mjs --project=<đồ án>` ở kit.

## 8. Nâng PostgreSQL

- Đọc ghi chú phát hành từ bản đang ghim tới bản mới (thay đổi không tương thích, `CREATE DATABASE`, quyền schema `public`, mã lỗi); bản 18 được hỗ trợ tới 2030-11-14.
- Kiểm bản chụp còn nạp được trên bản mới (Pagila cần PostgreSQL ≥ 18 và pgvector): chọn ảnh có tag số bản, ghi digest mới vào `docker-compose.yml`, `.github/workflows/checks.yml` và bảng ở mục 1.
- Chạy lại `load_snapshot.py`, `QA_REQUIRE_DB=1 python -m pytest tests/unit`, lần nháp `example`: các gác FG-30 → FG-38 và test mẫu phải vẫn đạt trước khi lần chạy chính thức dùng bản mới; kết quả trước / sau nâng không trộn trong một RTM (`code_hash` đổi theo compose).
- Nâng psycopg, pytest: sửa `pyproject.toml`, sinh lại `requirements-lock.txt` (lệnh ở mục 4), chạy lại toàn bộ test đơn vị; bẫy `conn.transaction()` (FG-30) chứng minh hành vi giao dịch của bản mới.

## Nguồn

- PostgreSQL 18: O tài liệu `/docs/18/` (CREATE DATABASE, template database mục 22.3, mức cô lập mục 13.2, khoá mục 13.3, xử lý lỗi tuần tự hoá mục 13.5, ràng buộc mục 5.5, quyền mục 5.8, phụ lục mã lỗi; đọc 2026-12-23) ([sources-core.md](sources-core.md) mục 2).
- psycopg 3: O tài liệu giao dịch, tham số truy vấn, lỗi (bản 3.3.10); pytest: O tài liệu fixture, marker (bản 9.2.0).
- Pagila: O repo tại commit ghim (LICENSE, file SQL); Chinook: O repo, release v1.4.5; GitHub Actions: O trang service container PostgreSQL.
- Ảnh, digest, vai, quyền, bẫy psycopg, thời gian, số dòng, luật `last_update`: lần thăm dò môi trường và lần chạy thử của topic (2026-12-23), chưa qua đồ án thật (Khuyến nghị).
