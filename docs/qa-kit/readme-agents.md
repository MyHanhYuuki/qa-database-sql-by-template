# Kho agent (agents)

Kho agent chung của kit: mỗi file định nghĩa một subagent của Claude Code, được copy vào `.claude/agents/` của đồ án theo bảng "Agent tham gia" của pipeline topic.

- **Agent**: 14 (intake, 11 agent theo bước, qa-reviewer, project-manager)
- **Đích khi copy**: `.claude/agents/<tên>.md`, `intake` luôn copy; README này thành `readme-agents.md`
- **Chuẩn file agent**: `doc-standard-core.md` mục 10
- **Tên**: agent gắn công cụ có hậu tố (`-playwright`, `-zap`, `-k6`, `-sql`); agent chung giữ tên
- **Điều phối**: `/qa-orchestrator` (`commands/`); agent không gọi nhau

## Mục tiêu

- Giữ một bản định nghĩa cho mỗi vai trong pipeline, dùng chung cho mọi topic có bước cần vai đó.
- Agent chung (intake, test-design, test-impl, bug-reporter, qa-reviewer, project-manager) không gắn công cụ: `tools:` trong kit là bộ gốc, phần riêng của topic nằm ở thẻ bước của `pipeline-<topic>.md`, `checklist-<topic>.md` và lớp công cụ ở `mcp-<topic>.md` mục 3 (hướng dẫn PM v0.2 mục 3.1); agent gắn công cụ (`-playwright`) giữ `tools:` đầy đủ.
- Mỗi agent tự ghi: dùng khi nào, đọc gì, ghi gì, không được làm gì, ai soát, tra mã quy tắc ở đâu (khối `## Phạm vi sử dụng`).
- Quy ước link: README này được copy sang `docs/qa-kit/`, còn file agent nằm ở `.claude/agents/`, nên mọi tên file ở đây ghi trong dấu `…`, không làm link.

## File

| File | Là gì | Dùng khi nào | Ai đọc | Ai ghi |
|---|---|---|---|---|
| `intake.md` | Bước [0a]: tiếp nhận yêu cầu test, đọc tài liệu, `intake.md` có nguồn từng ô, câu hỏi cho HITL #0; không chạm hệ thống | Người dùng đưa yêu cầu test; feature chưa có `intake.md` chốt | Claude Code khi `/qa-orchestrator` gọi (ở repo kit: phiên chính); người duyệt khi soát agent | Người giữ kit; đổi agent thì sửa tài liệu pipeline cùng commit (C-31) |
| `test-design.md` | Bước [1]: phân tích requirement, khám phá hệ thống thật, viewpoint, phiếu câu hỏi HITL #1 | Feature mới đã có `requirement/requirement.md` | Claude Code khi `/qa-orchestrator` gọi; người duyệt khi soát agent | Người giữ kit; đổi agent thì sửa tài liệu pipeline cùng commit (C-31) |
| `test-impl.md` | Bước [2]: test case và dữ liệu test, mỗi TC truy vết về AC | Sau HITL #1 | như trên | như trên |
| `script-gen-playwright.md` | Bước [3]: Page Object và spec Playwright, kiểm locator trên trình duyệt thật | Sau HITL #2; sửa code khi orchestrator giao | như trên | như trên |
| `executor-playwright.md` | Bước [4]: lần chạy chính thức, phân loại test fail, evidence, test tay | Sau luật trước lần chạy chính thức; chạy lại sau healer; test lại sau khi bug được sửa | như trên | như trên |
| `executor-zap.md` | Bước [4z] của topic `security-web-api`: chạy ZAP trong Docker qua script kiểm đích, RoE, file luật; xác minh từng cảnh báo, ghi `alerts.csv` | Quét thụ động trước bước [4], quét chủ động và xác minh sau bước [4] của feature bảo mật; quét lại khi test lại | như trên | như trên |
| `script-gen-k6.md` | Bước [3] và vòng sửa [5] của topic `performance-k6`: script hành trình k6, threshold theo tag từ `nfr.csv` đã duyệt, smoke và ca đối chứng nháp | Sau HITL #2; khi `triage.md` có `script-issue` của feature hiệu năng | như trên | như trên |
| `executor-k6.md` | Bước [4] của topic `performance-k6`: lần chạy chính thức trên môi trường dựng lại, smoke, ca đối chứng, baseline ×3; phân loại theo nhãn của topic | Sau luật trước lần chạy chính thức và cổng pre-flight; test lại | như trên | như trên |
| `script-gen-sql.md` | Bước [3] và vòng sửa [5] của topic `database-sql`: test pytest + psycopg từ TC, kế hoạch dữ liệu, sổ truy vấn đối soát; fixture giao dịch, đối chứng âm, lần nháp | Sau HITL #2; khi `triage.md` có `script-issue` của feature cơ sở dữ liệu | như trên | như trên |
| `executor-sql.md` | Bước [4] của topic `database-sql`: lần chạy chính thức bằng `run_tests.py --official` trên CSDL mới từ bản chụp, baseline trước / sau, x/N; phân loại theo nhãn của topic | Sau luật trước lần chạy chính thức; test lại | như trên | như trên |
| `healer-playwright.md` | Bước [5]: sửa tối thiểu code test của TC `script-issue`, tối đa 2 vòng mỗi TC | `triage.md` có `script-issue` | như trên | như trên |
| `bug-reporter.md` | Bước [6]: tái hiện độc lập bug đã duyệt, thử biến thể, viết `defects.md` | Sau HITL #3 | như trên | như trên |
| `qa-reviewer.md` | Soát tĩnh đầu ra của một bước theo checklist `CK-<bước>-nn` (họ chung ở agent, họ riêng ở `checklist-<topic>.md`), chỉ báo cáo | Sau [0a], mỗi bước, mỗi vòng healer, review cuối [8], báo cáo hoàn tất [9] | như trên | như trên |
| `project-manager.md` | Soát cấp dự án theo PMBOK bản 8: phạm vi, tiến độ, ngân sách, rủi ro dự án, quản trị cổng, nhất quán tài liệu; chỉ báo cáo | Mở đồ án, đổi quy trình, cuối đợt [9]; soát kit; chỉ copy khi pipeline của topic ghi ở **Agent tham gia** | như trên | như trên |

## Pipeline và agent ở từng bước

Sơ đồ gọn lấy topic `web-api-playwright` làm ví dụ, cho thấy agent ở từng bước, cổng của người và lượt soát của qa-reviewer.
Agent của từng topic: mục `## Agent của topic` trong README của topic (`readme-<topic>.md` sau khi copy); luồng đầy đủ (vòng làm lại, nhánh bác bug): `pipeline-<topic>.md` mục 2. Hình khối: chữ nhật = lệnh điều phối, agent theo bước; bo tròn = qa-reviewer; hình thoi = cổng của người; lục giác = luật do orchestrator áp.

```mermaid
flowchart TD
    OR["/qa-orchestrator"]
    S0["[0a] intake"]
    H0{"HITL #0<br/>phạm vi, đích được phép"}
    S1["[1] test-design"]
    H1{"HITL #1<br/>trả lời câu hỏi"}
    S2["[2] test-impl"]
    H2{"HITL #2<br/>duyệt test case"}
    S3["[3] script-gen-playwright"]
    G3{{"Luật trước lần<br/>chạy chính thức"}}
    S4["[4] executor-playwright"]
    S5["[5] healer-playwright<br/>khi có script-issue"]
    H3{"HITL #3<br/>duyệt bug"}
    S6["[6] bug-reporter"]
    S7["[7] RTM (script)"]
    QR(["qa-reviewer<br/>soát sau mỗi bước"])
    S8(["[8] qa-reviewer<br/>review cuối"])
    HC{"Cổng commit / push"}
    S9["[9] hoàn tất đợt test"]
    OR --> S0 --> H0 --> S1 --> H1 --> S2 --> H2 --> S3 --> G3 --> S4
    S4 -. "script-issue" .-> S5
    S5 -. "chạy lại" .-> S4
    S4 -- "real-bug, spec-gap" --> H3 --> S6 --> S7
    S4 -- "không có bug" --> S7
    S7 --> S8 --> HC --> S9
    S0 -.-> QR
    S1 -.-> QR
    S2 -.-> QR
    S3 -.-> QR
    S4 -.-> QR
    S5 -.-> QR
    S7 -.-> QR

    classDef agent fill:#E1F5EE,stroke:#1D9E75,color:#1b1b1b
    classDef review fill:#E8E6FA,stroke:#6a5fc9,color:#1b1b1b
    classDef human fill:#FAEEDA,stroke:#BA7517,color:#1b1b1b
    classDef file fill:#FAECE7,stroke:#D85A30,color:#1b1b1b
    class OR,S0,S1,S2,S3,S4,S5,S6,S7,S9,G3 agent
    class QR,S8 review
    class H0,H1,H2,H3,HC human
```

Đọc sơ đồ:

- HITL #0 dừng riêng khi có đích mới hoặc câu blocking; feature sau cùng đích thì gộp vào HITL #1 (`pipeline-principles-core.md` mục 3.2).
- Nét đứt tới qa-reviewer: sau mỗi bước (và sau bước 6 + 7 gộp) qa-reviewer soát rồi mới tới cổng kế tiếp; HITL #1 sau soát bước 1, HITL #2 sau soát bước 2.
- Bước [3] không có HITL ngay sau; lục giác là luật orchestrator áp trước lần chạy chính thức.
- Bước [5] là vòng, chỉ chạy khi có `script-issue`; bước [9] chạy khi hết đợt test.

## Agent đọc gì, ghi gì

Đường dẫn trong bảng là của đồ án mẫu (thư mục kết quả `qa-runs/<feature>/`); topic khác ghi đường dẫn của mình ở `pipeline-<topic>.md` mục 3.

| Agent | Đọc | Ghi | Quy tắc, checklist chính | Trình duyệt (MCP) |
|---|---|---|---|---|
| intake | lời yêu cầu, tài liệu người dùng chỉ | `intake.md`, `q-and-a.md` mục "Tiếp nhận" | C-18, C-39, C-47, C-50; CK-INT | Không (không Bash) |
| test-design | `requirement/`, `intake.md`, `knowledge-base/q-and-a-archive.md` | `spec-review.md`, `viewpoint.csv`, `q-and-a.md`, `known-issues.md`, `improvements.md` | C-19, C-47; thẻ bước 1; CK-REQ, CK-TD | Ghép lúc copy (Bash chỉ cho script khám phá, ra thư mục nháp) |
| test-impl | `viewpoint.csv`, `q-and-a.md` (câu `Answered`), `known-issues.md`, `spec-review.md` | `test-cases.csv`, `test-data.md`; khi có biến thể mới: `spec-review.md`, `viewpoint.csv`, `known-issues.md` | C-10, C-46, LC-16, PW-33, PW-37; CK-TI | Không |
| script-gen-playwright | `test-cases.csv`, `test-data.md`, `spec-review.md`, `tests/` | `tests/pages/`, `tests/specs/<feature>.spec.ts`, `tests/data/` | C-02, PW-01, PW-05, PW-17, PW-18, PW-33, PW-34, PW-39 → PW-42; CK-SG | Có |
| executor-playwright | spec, phạm vi do orchestrator giao, `triage.md` (lần chạy lại) | `run-results/` (`run-*.json`, `evidence-*.json`, `manual-*.json`, `labels.json`), `triage.md`, `evidence/` | C-04, C-08, PW-19, PW-21, PW-24, PW-25; CK-EXEC | Có, chỉ cho test tay (lần chạy chính thức bằng CLI) |
| healer-playwright | `triage.md` mục script-issue, `run-results/`, `test-cases.csv` | `tests/` (chỉ TC được giao), `healing-log.md` | PW-01, PW-02, PW-03, PW-07, PW-18; CK-HEAL | Có |
| script-gen-k6 | `nfr.csv` (dòng `approved`), `scenarios.csv`, `workload-model.md`, `test-data.md`, `k6/` | `k6/journeys/`, `k6/lib/`, `k6/data/`, mục "Sửa script" của `triage.md` | PF-01, PF-03, PF-05, PF-08, PF-14, PF-15; CK-PF | Không |
| executor-k6 | script, `scenarios.csv`, `nfr.csv`, `pre-flight.md` | `run-results/run-<UTC>.json`, `triage.md` | PF-04, PF-07, PF-09, PF-10, PF-12; CK-PF | Không |
| script-gen-sql | `test-cases.csv`, `data-plan.md`, `casebook.md`, `tests/` | `tests/test_<nhóm>.py`, `db/migrations/`, mục "Sửa code test" của `triage.md` | DB-03, DB-06 → DB-08, DB-16, DB-19; CK-DB | Không |
| executor-sql | test, `test-cases.csv`, `data-plan.md` | `run-results/run-<UTC>.json`, `triage.md` | DB-06, DB-14, DB-17, DB-20; CK-DB | Không |
| project-manager | phạm vi do orchestrator giao, tài liệu dự án | `reviews/pm/<yyyymmdd>-<chủ đề>.md` | C-27, C-47, C-48 | Không (không Bash) |
| bug-reporter | bug đã duyệt trong `triage.md`, `known-issues.md`, `test-cases.csv`, `requirement/`, `q-and-a.md`, `run-results/`, `evidence/` | `defects.md`, `evidence/bugs/*/manual/`, `tests/repro/<feature>.repro.ts` | C-16, C-26, C-42, LC-16, LC-19; thẻ bước 6; CK-DEF | Ghép lúc copy |
| qa-reviewer | đầu ra của bước, mọi tài liệu trước đó, cột "Lần sau soi chỗ nào" của hai file bài học | `reviews/review-<bước>.md` (review hoàn tất của đợt: `reviews/review-completion-<đợt>.md` cấp repo) | C-08, C-14, C-15, C-24, LC-15; họ chung và `checklist-<topic>.md` | Ghép lúc copy |

- Mã `C-` tra ở `rules-core.md`, `PW-` ở `rules-<topic>.md`, `LC-` / `LPW-` ở `lessons-learned-*.md` (cùng thư mục `docs/qa-kit/` sau khi copy); nhãn **Tra mã** của mỗi agent ghi lại điều này.
- Cột MCP: agent gắn công cụ khớp dòng `tools:` trong kit (K9); agent chung nhận lớp công cụ ở `mcp-<topic>.md` mục 3 lúc copy (CK-KICKOFF-21; máy kiểm của kit K21 so bản copy).

## Liên hệ với thư mục khác

- `commands/qa-orchestrator-<topic>.md` (sau khi copy: `.claude/commands/qa-orchestrator.md`): gọi agent theo bước, gọi qa-reviewer sau mỗi bước, dừng ở cổng; agent không tự gọi agent khác.
- `core/`: `pipeline-principles-core.md` (vai, luật vận hành, vòng soát), `rules-core.md`, `lessons-learned-core.md`, `doc-standard-core.md` mục 10 (khuôn file agent).
- `topics/<topic>/`: `pipeline-<topic>.md` mục 3 (bảng vai, cũng là danh sách agent phải copy) và mục 4 (thẻ bước: phần riêng của topic cho agent chung), `checklist-<topic>.md` (họ checklist riêng), `rules-<topic>.md`, `mcp-<topic>.md` mục 3 (công cụ được cấp), `tooling-<topic>.md` mục 5 (khuôn CSV mà agent đọc, ghi).
- `tools/check-kit.mjs` (chỉ ở kit, không copy sang đồ án): kiểm frontmatter, bảng công cụ MCP (K9), độ dài thân bài so với bản nguồn (K11).
- Sau khi copy: agent nằm ở `.claude/agents/`, lệnh điều phối ở `.claude/commands/`, các file `core/`, `topics/<topic>/` nói ở trên nằm chung `docs/qa-kit/`; README này là `docs/qa-kit/readme-agents.md`.

## Nguồn

- Bảng file, bảng đọc / ghi: khối `## Phạm vi sử dụng` của từng agent và bảng vai ở `pipeline-web-api-playwright.md` mục 3, đối chiếu lúc viết README (kit v0.1).
- Quy ước README và tên khi copy: quyết định chủ kit 22; tên agent: quyết định chủ kit 7.
- v0.2 (cụm 8b): `script-gen-k6`, `executor-k6` của topic `performance-k6` (quyết định chủ kit 21; hướng dẫn PM v0.2 mục 3.8).
- v0.2 (cụm 8c): `script-gen-sql`, `executor-sql` của topic `database-sql` (quyết định chủ kit 21; hướng dẫn PM v0.2 mục 2.3 (e), 3.8).
- v0.2 (cụm 8-0): `intake` (quyết định chủ kit 30), `project-manager` (quyết định chủ kit 26), tách phần Playwright khỏi agent chung (hướng dẫn PM v0.2 mục 3.1, 3.7).
