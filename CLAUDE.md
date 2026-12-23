# CLAUDE.md: qa-database-sql-by-template

Đồ án kiểm thử cơ sở dữ liệu của luồng thuê và thanh toán trên bộ dữ liệu mẫu Pagila nạp vào PostgreSQL cục bộ, bằng SQL, pytest và psycopg, với pipeline AI agent.

- **Phiên bản kit**: v0.2.0-dev+37c4203
- **Topic**: database-sql (không có topic nền)
- **Bản công khai để tham khảo**: Pagila, repo https://github.com/devrimgunduz/pagila (PostgreSQL License), commit `6ea53f8` (từ bản `pagila-v4.1.2`); không có đặc tả nghiệp vụ chính thức
- **Môi trường chạy test**: `postgresql://127.0.0.1:55432`, PostgreSQL 18.7 kèm pgvector trong Docker (`docker-compose.yml`, ảnh ghim digest); bản chụp tải theo URL ghim và SHA-256 (`db/snapshots.json`), không commit; mỗi lần chạy sao một CSDL dùng một lần từ template
- **Người duyệt**: chủ đồ án ở mọi cổng HITL; đợt 2026-12-23 ủy quyền HITL #0 → #3 cho orchestrator (bảng "Cổng ủy quyền" của `qa-runs/pagila-rental-payment/q-and-a.md`); project-manager và qa-reviewer xác nhận các cổng thay chủ đồ án ngày 2026-12-23

## Đọc trước
1. `CLAUDE.md` này.
2. `docs/qa-kit/rules-core.md`, rồi `docs/qa-kit/rules-database-sql.md`.
3. `docs/qa-kit/pipeline-principles-core.md`, rồi `docs/qa-kit/pipeline-database-sql.md`.
4. `docs/qa-kit/lessons-learned-core.md`, rồi `docs/qa-kit/lessons-learned-database-sql.md`.
5. `docs/qa-kit/doc-standard-core.md`.
6. Khi cần: `tooling-database-sql.md`, `template-casebook-database-sql.md`, `glossary-*`, `template-*`, `sources-core.md` trong `docs/qa-kit/`; bản đồ `docs/qa-kit/README.md`, rồi `readme-*.md`.

Hai file nói khác nhau: theo thứ tự hiệu lực ở `docs/qa-kit/rules-core.md` mục 1 (rules, rồi pipeline, rồi orchestrator, rồi agent).

## Cấu trúc
- Tài liệu kit: `docs/qa-kit/` (bản đồ: `docs/qa-kit/README.md`); phiếu môi trường đã điền: `docs/qa-kit/setup-env-database-sql.md`
- Agent: `.claude/agents/`; lệnh: `.claude/commands/qa-orchestrator.md`
- Hệ thống được test: `docker-compose.yml`, `qa-targets.json`, `db/` (bản chụp, nạp, migration), `docs/he-thong-duoc-test.md`; kế hoạch test: `docs/ke-hoach-kiem-thu.md`; nhật ký AI: `docs/ai-log.md`
- Script: `scripts/` (chạy test, migration, khám phá, máy kiểm, RTM); test: `tests/test_*.py`; test đơn vị của script: `tests/unit/`
- Kết quả feature: `qa-runs/<feature>/` (`intake.md`, `q-and-a.md`, `requirement/`, `spec-review.md`, `viewpoint.csv`, `casebook.md`, `test-cases.csv`, `data-plan.md`, `triage.md`, `defects.md`, `evidence/bugs/`, `rtm.md`, `run-results/`, `reviews/`, `explore/`)
- Review cấp repo: `reviews/` (hoàn tất), `reviews/pm/` (project-manager)
- `qa-runs/example/`, `tests/test_*_example.py`: bộ mẫu của code mẫu (smoke của bước 0, dữ liệu của test đơn vị), không phải feature

## Lệnh
- Mật khẩu chỉ ở dòng lệnh: `QA_DB_ADMIN_PASSWORD`, `QA_DB_TEST_PASSWORD`; không ghi vào file nào của repo.
- Docker: `docker --context default compose up -d --wait`; dọn: `docker --context default compose down -v --remove-orphans` (giữ ảnh).
- `python -m pip install --require-hashes -r requirements-lock.txt`; `python db/load_snapshot.py`
- `QA_DB_ADMIN_PASSWORD=… QA_DB_TEST_PASSWORD=… QA_REQUIRE_DB=1 python -m pytest tests/unit`; `python scripts/check_sql.py`; `python scripts/check_docs.py`
- Kiểm đích trước công cụ khác: `python scripts/check_target.py postgresql://host:cổng`
- Khám phá chỉ đọc (bước 1): `python scripts/explore.py pagila <file.sql>`
- Lần chạy nháp: `python scripts/run_tests.py <feature> --draft` (ghi `test-results/db-draft/`)
- Lần chạy chính thức: `python scripts/run_tests.py <feature> --official` (chỉ executor-sql; cần nhãn `Chốt HITL #0`, `#1`, `#2` và file quyết định lần chạy đã commit)
- RTM: `python scripts/build_rtm.py <feature>`; so nháp với lần chính thức (CI): `python scripts/compare_draft.py <feature>`

## Bắt đầu chức năng mới
- Yêu cầu test mới: chạy tiếp nhận `[0a]` trước; không kết nối CSDL khi `intake.md` chưa có `Chốt HITL #0` (`docs/qa-kit/pipeline-principles-core.md` mục 3.2).
- Đặt tên `<feature>` theo `docs/qa-kit/pipeline-database-sql.md` mục 7 (`<bộ dữ liệu>-<nhóm bảng hay luồng>`).
- Số trống tiếp theo: `BUG-08`, `Q24`, migration `003`.
- Oracle chỉ từ requirement và câu trả lời `Qn`; số đếm trên dữ liệu mẫu là quan sát `O-xx` (C-09, DB-03).

## Xử lý phát hiện review, báo tiến độ, tài liệu
Theo `docs/qa-kit/rules-core.md` C-24 đến C-34 (ngôn ngữ tài liệu: tiếng Việt).

## Git
- Commit và push ở các mốc: chủ đồ án cho phép agent tự commit và push ở mỗi mốc của đợt 2026-12-23 (`docs/ke-hoach-kiem-thu.md` mục 10); ngoài phạm vi đó hỏi chủ đồ án trước khi push (C-35).
- Tác giả commit: `MyHanhYuuki <87911349+MyHanhYuuki@users.noreply.github.com>` (git config của repo); không thêm dòng `Co-Authored-By` (C-37).
- Nhánh chính: main; CI: `.github/workflows/checks.yml` (PostgreSQL service ghim digest, test đơn vị, máy kiểm, nháp mọi feature so với lần chính thức, RTM khớp bản commit), `.github/workflows/gitleaks.yml` (quét bí mật).
