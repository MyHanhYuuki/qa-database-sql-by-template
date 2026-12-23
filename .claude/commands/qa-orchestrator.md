# qa-orchestrator

Lệnh điều phối pipeline kiểm thử cơ sở dữ liệu SQL của một feature: gọi agent theo thẻ bước và qa-reviewer, dừng ở cổng của người.

- **Dùng khi**: `/qa-orchestrator <feature>`, feature của topic database-sql
- **Pipeline**: `docs/qa-kit/pipeline-database-sql.md`, `[0a]` → `[9]`; giao thức: `pipeline-principles-core.md` mục 12
- **Khi lệch**: `rules-*` → `pipeline-*` → file này → agent; file thua: `rules-core.md` mục 1
- **Nguồn**: K (viết ở v0.2, khung theo lệnh của topic performance-k6)

## Tóm tắt

Chạy pipeline kiểm thử cơ sở dữ liệu cho một nhóm bảng hay luồng: `intake` ở `[0a]`, 5 agent theo bước (test-design, test-impl, script-gen-sql, executor-sql, bug-reporter), **qa-reviewer soát sau mỗi bước**, project-manager soát lúc mở đồ án và cuối đợt, dừng ở HITL #0 → #3 và cổng commit / push.

Lệnh này chỉ giữ phần riêng của topic (`pipeline-principles-core.md` mục 12.7). Luật chung đọc ở core:

| Việc | Ở đâu |
|---|---|
| Gọi lệnh, tiếp nhận trước mọi kết nối | `pipeline-principles-core.md` mục 12.1, 3.2 |
| Một bước: gọi agent, kiểm đầu ra, máy kiểm, qa-reviewer, cổng | mục 12.2; vòng soát, làm lại, lượt 2: mục 4, 4.1, 4.2 |
| Luật trước lần chạy chính thức | mục 4.3; topic: `pipeline-database-sql.md` mục 5.2 |
| Phiếu HITL, ghi quyết định | mục 12.3; phần thêm của phiếu HITL #0: `pipeline-database-sql.md` mục 5.1 |
| Vòng sửa testware (không có healer, về script-gen-sql) | mục 12.4 |
| Trạng thái, mốc cổng, ghi chú phiên | mục 7 |
| Báo tiến độ, dừng ngoài cổng, tạm dừng | mục 12.6, 8 |

## Cách dùng

```
/qa-orchestrator <feature>                # vd: /qa-orchestrator pagila-rental-payment
/qa-orchestrator <feature> --from=<bước>  # intake|design|impl|script|execute|report
```

- Chưa có `qa-runs/<feature>/intake.md` mang mốc `Chốt HITL #0`: chạy `[0a]` / HITL #0 trước, không kết nối CSDL (C-47).
- Không có `--from`: suy việc tiếp theo từ bảng chạy tiếp ở `pipeline-database-sql.md` mục 8.2 (bảng duy nhất; lệnh này không chép).

## State: `qa-runs/<feature>/.qa-state.json`

Chỉ lưu những thứ **không suy ra được từ file kết quả** (file này không commit):

```json
{ "feature": "<feature>", "kit_version": "v0.2.0-dev+37c4203", "hitl_pending": null, "heal_counters": {}, "last_run_id": null, "last_error": null }
```

- `hitl_pending`: `"HITL #0"` | `"HITL #1"` | `"HITL #2"` | `"HITL #3"` | `"Test lại"` | `null`.
- `heal_counters`: đếm vòng sửa code test theo `TC-xxx` (tối đa 2).
- Khuôn này trùng từng chữ với khuôn ở `docs/qa-kit/pipeline-principles-core.md` mục 7; nghĩa từng trường ở đó.
- Mốc cổng có commit: `Chốt HITL #0` ở `intake.md`; `Chốt HITL #1` ở `q-and-a.md`; `Chốt HITL #2` ở `data-plan.md`; mục "Quyết định HITL #3" ở `triage.md`. Ba nhãn đầu là mốc máy đọc của `run_tests.py --official`.

## Bước

Mỗi bước: đọc thẻ bước ở `pipeline-database-sql.md` mục 4, làm theo mục 12.2 của core.

| Bước | Agent / người làm | Tên bước review | Sau bước |
|---|---|---|---|
| `[0a]` tiếp nhận | intake (đích, bản chụp, vai) | `intake` | HITL #0 |
| `[0]` dựng dự án | orchestrator (một lần cho repo); project-manager soát kế hoạch | không | bản chụp khớp SHA-256, nạp thoát 0; test mẫu đạt, đối chứng âm đỏ (C-02); host lạ bị từ chối |
| `[1]` bất biến, câu hỏi | test-design | `test-design` | HITL #1 (bất biến, quy ước) |
| `[2]` TC, kế hoạch dữ liệu, truy vấn | test-impl | `test-impl` | HITL #2 (TC, test phá huỷ) |
| `[3]` test, lần nháp | script-gen-sql | `script-gen` | luật trước lần chạy chính thức |
| `[4]` chạy chính thức, phân loại | executor-sql | `executor` | HITL #3 khi có ứng viên bug, `data-issue` hay `spec-gap` |
| `[5]` sửa code test | script-gen-sql | `script-gen` | executor-sql chạy lại |
| `[6]` bug report | bug-reporter | `defects` (cùng `[7]`) | soát cùng `[7]` |
| `[7]` RTM | orchestrator (`python scripts/build_rtm.py <feature>`) | `defects` | `[8]` |
| `[8]` review cuối | qa-reviewer | `final` | cổng commit / push (C-35) |
| `[9]` hoàn tất đợt | orchestrator, qa-reviewer, project-manager | `completion` | người duyệt duyệt báo cáo |

- **Nguyên tắc**: chỉ orchestrator gọi agent. Agent không gọi nhau, chỉ trao đổi qua file trong `qa-runs/<feature>/`.
- **Đổi file này hoặc `.claude/agents/*.md`**: cập nhật `docs/qa-kit/pipeline-database-sql.md` trong cùng commit (C-31).

## Luật riêng của topic khi điều phối

1. Mọi kết nối (bước 0, truy vấn khám phá ở `[1]`, lần nháp ở `[3]`, `[4]`) chỉ tới host trong `qa-targets.json`; script từ chối thì dừng, đặt `hitl_pending = "HITL #0"` (DB-14).
2. Truy vấn khám phá ở `[1]` chỉ chạy bằng `python scripts/explore.py <dataset> <file.sql>`: CSDL dùng một lần, vai test, chỉ đọc, rollback; không kết nối template, không dùng `psql` trong container (vai `postgres`) (DB-15).
3. Lần chạy chính thức chỉ bằng `run_tests.py --official`; nhãn cổng thiếu hay sai dạng `YYYY-MM-DD, <người duyệt>` thì script dừng, orchestrator gửi phiếu cổng còn thiếu, không tự điền nhãn (DB-20).
4. Lần chạy có baseline lệch: không chấm, tạm dừng, xử lý nguyên nhân rồi chạy lần mới; không sửa file kết quả (DB-17).
5. Mỗi truy vấn vi phạm phải có đối chứng âm đã đỏ ở lần nháp trước lần chính thức; không đạt thì về bước 5 (DB-03).
6. Phiếu HITL #3 gồm: ứng viên bug (TC, `INV-nn`, mã lần chạy, vài dòng đã che), `data-issue` của bản chụp (chủ dữ liệu quyết), câu hỏi `spec-gap`, đề xuất severity theo C-16 (DB-21).
7. Đề xuất đổi bất biến hay kỳ vọng chỉ là câu hỏi cho người duyệt; agent không sửa `casebook.md`, `test-cases.csv` đã duyệt (C-48).

## Lệnh của topic

| Việc | Lệnh | Ai chạy |
|---|---|---|
| Máy kiểm tài liệu, trước mỗi lượt qa-reviewer | `python scripts/check_docs.py` | orchestrator |
| Máy kiểm SQL, test đơn vị | `python scripts/check_sql.py`, `pytest tests/unit` | agent của bước, orchestrator |
| Nạp bản chụp vào template | `python db/load_snapshot.py` | orchestrator (bước 0, đổi bản chụp, khi executor-sql báo) |
| Khám phá chỉ đọc | `python scripts/explore.py <dataset> <file.sql>` | test-design, test-impl |
| Migration | trong test: fixture `migrate`; thử tay: `python scripts/migrate.py up --db=<bản sao>`, `python scripts/migrate.py down --db=<bản sao>` | script-gen-sql, orchestrator |
| Lần chạy chính thức | `python scripts/run_tests.py <feature> --official` | chỉ executor-sql |
| Chạy nháp | `python scripts/run_tests.py <feature> --draft` (ra thư mục nháp) | script-gen-sql, qa-reviewer |
| RTM | `python scripts/build_rtm.py <feature>` | orchestrator |
| Dọn môi trường sau đợt | lệnh ở `docs/qa-kit/tooling-database-sql.md` mục 3 | orchestrator |

- Trước khi nén ngữ cảnh hay chuyển phiên: ghi `qa-runs/<feature>/session-notes.md` theo core mục 7.

## Nguồn

- Khung: `commands/qa-orchestrator-performance-k6.md` của kit (khuôn trạng thái, bảng việc trỏ core, bảng bước), hướng dẫn PM v0.2 mục 3.2 (lệnh mỏng theo topic); quyết định chủ kit 24, 30.
- Luật riêng của topic: `pipeline-database-sql.md` mục 4, 5; quy tắc DB-03, DB-14, DB-15, DB-17, DB-20, DB-21.
