# Nguồn của kit (sources-core)

Mã nguồn, nơi mỗi mục nguồn đã tới trong kit, sổ xung đột, quyết định chủ kit và mã soát được trích.

- **Mã nguồn**: P, L, O, K, B, W, S, H (mục 1)
- **Đối chiếu**: R1–R31, lời dặn, ai-log #1–#24, L1–L21, đề xuất bổ sung (mục 2)
- **Sổ xung đột**: 36 dòng (mục 3)
- **Quyết định, mã soát**: quyết định chủ kit (mục 6), mã soát và đề xuất (mục 7)
- **Mốc**: kit v0.1, bản gom `ccf6531` (2026-12-11)

## 1. Mã nguồn

| Mã | Nguồn | Commit lúc hợp nhất | Trạng thái | Dùng thế nào |
|---|---|---|---|---|
| `P` | playwright-ai-qa-portfolio (repo công khai của chủ kit; URL ở `CHANGELOG.md` mục "Nguồn bài học", chỉ ở kit) | `867d71c` | Đã chạy thật: 5 feature, 231 TC, 57 bug riêng (64 bug report) | Nguyên văn tối đa; ưu tiên 1 |
| `L` | learn-ai-automation-test (repo công khai của chủ kit; URL ở `CHANGELOG.md` mục "Nguồn bài học", chỉ ở kit): `CLAUDE.md`, `MyHanhThem/`, `.claude/`, `kb/`, `README.md` | `bfdb6e8` | Đồ án học trước P; P phát triển tiếp từ đây | Được trích nguyên văn cả thư mục gốc (quyết định chủ kit 3); ưu tiên 2 |
| `O` | Tài liệu chính thức: ISTQB CTFL v4.0.1 (https://www.istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf), playwright.dev, OWASP API Security Top 10 2023, GitHub Docs; nguồn của từng topic v0.2: mục 2.9 (`security-web-api`), 2.11 (`performance-k6`), 2.13 (`database-sql`) | (bản web lúc đọc, 2026-12) | Đã đọc nguồn trong đợt soát; cách áp vào kit chưa chạy thật | Diễn giải, ghi mục; hiệu lực Khuyến nghị; ưu tiên 3 |
| `K` | Quyết định của chủ kit (2026-12-11 → 2026-12-14; mục 6), hướng dẫn hợp nhất v0.1 của PM, QA, hướng dẫn v0.2 và các lượt soát kit (mục 7) | | Quyết định đã chốt: Bắt buộc; đề xuất soát chưa chốt và ý của kit chưa chạy thật (đề xuất ADD, TPL, AGT đã nhận, phần kit tự viết): Khuyến nghị | Ghi số quyết định (vd "quyết định chủ kit 8"), mã phát hiện (vd "F-18", "SQ-A01"), mã đề xuất (vd "ADD-04") hoặc "K (ý của kit)" |
| `W` | qa-web-api-playwright-by-template: đồ án đầu tiên dựng từ kit (topic `web-api-playwright`, một feature web đăng nhập trên hệ thống mẫu chạy cục bộ; repo riêng, không link) | `8c4979d` (lúc đưa bài học về kit, 2026-12-18) | Đã chạy hết pipeline của feature đầu: 19 TC, 4 bug, lần chạy chính thức, review cuối; bài học lúc đóng đồ án đánh số 1–18 | Trích `W ai-log #n`, `W review script-gen <mã>`, `W bài học n`; viết gọn, bỏ tên hệ thống, tên feature và địa chỉ cục bộ; hiệu lực Khuyến nghị (bài học mới ở một đồ án, [lessons-learned-core.md](lessons-learned-core.md) mục 3.3); đích từng bài học ở mục 2.8 |
| `S` | qa-security-zap-playwright-by-template: đồ án bảo mật đầu tiên dựng từ kit (topic `security-web-api`, một feature phân quyền qua API trên ứng dụng huấn luyện chạy cục bộ; repo riêng, không link) | `b71faa7` (lúc đưa bài học về kit, 2026-12-20) | Đã chạy hết pipeline `[0a]` → `[9]` của một feature: lần chạy chính thức, quét thụ động, bug đã duyệt, RTM, review cuối; bài học đánh số 1–23 (23 thêm sau khi đóng đồ án) | Trích `S ai-log #n`, `S review <bước> <mã>`, `S bài học n`; viết gọn, bỏ tên feature, endpoint và chi tiết lỗ hổng của hệ thống được test; hiệu lực Khuyến nghị (mới gặp ở một đồ án, `lessons-learned-core.md` mục 3.3); đích từng bài học ở mục 2.10 |
| `H` | qa-performance-k6-by-template: đồ án hiệu năng đầu tiên dựng từ kit (topic `performance-k6`, một hành trình ghi dữ liệu có token trên hệ thống mẫu chạy cục bộ; repo riêng, không link); chữ H (hiệu năng) vì P đã là nguồn gốc của kit | `2abcda5` (lúc đưa bài học về kit, 2026-12-23) | Đã chạy hết pipeline `[0a]` → `[9]` của một feature: 14 lần chạy chính thức (smoke, 5 ca đối chứng, baseline ×3, stress, spike ×3, soak), bảng SLO, review cuối; bài học đánh số 1–18 (18 thêm sau khi đóng đồ án) | Trích `H ai-log #n`, `H bài học n`; viết gọn, bỏ số đo riêng của hệ thống được test khi không cần cho bài học; hiệu lực Khuyến nghị (mới gặp ở một đồ án, `lessons-learned-core.md` mục 3.3); đích từng bài học ở mục 2.12 |
| `B` | ai-chatbot-testing: đồ án chatbot dùng LLM của chủ kit (repo riêng, không link) | `bbdc77a` (lúc trích, 2026-12-14) | Đang chạy, chưa đóng (chưa qua CK-CLOSE); có hồ sơ cổng ở `approvals/`, `reviews/` | Trích nguyên văn như P (ghi `B <file>` hay `B ai-log #n`); hiệu lực theo quyết định chủ kit 25 ([doc-standard-core.md](doc-standard-core.md) mục 8); trái P hay L thì ghi sổ xung đột, hỏi chủ kit |

- Cách ghi nguồn và mã trong từng file: [doc-standard-core.md](doc-standard-core.md) mục 8, 9.
- Đường dẫn trong dòng nguồn (vd "nguồn P: `.claude/agents/executor.md`", "nguồn L: `.claude/agents/healer.md`") là file của repo nguồn ở commit ghi trong bảng, không phải file của đồ án; agent của kit đã đổi tên (quyết định chủ kit 7). (ST-32)
- ISTQB chỉ dùng các mục đã đọc trực tiếp trong PDF ở đợt soát QA: 1.2.3, 1.4.1, 1.4.3, 1.4.4, 2.2.3, 3.2.2, 4.4.2, 5.1.3, 5.3.1, 5.3.2, 5.5.
- ISO/IEC/IEEE 29119-3: chưa đọc bản chuẩn; chỉ nhắc tên khung như kế hoạch kiểm thử của P đã ghi.
- Nguồn B nâng mức khi đồ án đóng đợt: đổi dòng B ở bảng trên (commit, trạng thái), nâng hiệu lực các khối trích B, ghi `CHANGELOG.md` của kit.
- Mã đề xuất `ADD-nn`, `TPL-nn`, `AGT-nn` là của danh sách 41 đề xuất bổ sung trong đợt hợp nhất; mục nhận vào kit ghi mã ở dòng **Nguồn**; nghĩa và trạng thái từng mã ở mục 7; mục hoãn có mã `BL-nn` của `BACKLOG.md` (chỉ ở kit).
- **Bản gom**: bản gom nguyên văn các nguồn trước khi hợp nhất, commit mốc `ccf6531` của repo kit (chỉ ở kit); "bản gom `AGENTS.md`" là file `AGENTS.md` của bản gom đó.
- **Chỉ ở kit**: các file `BACKLOG.md`, `CHANGELOG.md`, `AGENTS.md`, `tools/check-kit.mjs`, `reviews/` của repo kit không copy sang đồ án; chỗ nào trong file đã copy nhắc tới chúng là để tra lịch sử, đồ án không cần mở.

## 2. Mục nguồn đã đi đâu

Bảng này thay cho file `build-spec-e2e-api-playwright.md` của bản gom (đã bỏ). Mã `PW-nn` định nghĩa ở `rules-web-api-playwright.md`; "§n" là mục của file đích.

### 2.1 Quy tắc R1–R31 (L `MyHanhThem/yeu-cau-build-he-thong-qa.md` mục 3)

| Mã gốc | Đích | Mã gốc | Đích |
|---|---|---|---|
| R1 | C-01 | R17 | C-21 |
| R2 | PW-09 | R18 | PW-01 |
| R3 | C-02 | R19 | `rules-web-api-playwright.md` (chờ, flaky) |
| R4 | C-07 | R20 | C-09 + PW-17 + PW-19 |
| R5 | C-04 (+ PW-10) | R21 | PW-07 |
| R6 | PW-10 | R22 | PW-11 |
| R7 | C-06 | R23 | PW-12 |
| R8 | C-03 | R24 | C-35, C-36 |
| R9 | C-05 | R25 | C-37 |
| R10 | C-13 | R26 | C-39 |
| R11 | C-24 | R27 | C-40 |
| R12 | C-25 | R28 | C-41 |
| R13 | C-18 | R29 | C-26 |
| R14 | C-19 | R30 | C-27 |
| R15 | C-20 | R31 | C-29 (chi tiết ở `doc-standard-core.md`) |
| R16 | C-22 (câu 1), C-24 (câu 2) | | |

### 2.2 Mười hai lời dặn (nguồn P: `docs/learning/00-loi-dan-truoc-khi-bat-dau.md`)

- Cả 12 lời dặn: [rules-core.md](rules-core.md) mục 2, nguyên văn.
- Quy tắc trỏ về lời dặn: lời dặn 3 → cổng HITL #1 ([pipeline-principles-core.md](pipeline-principles-core.md) mục 3); 4 → C-02; 7 → LPW-02; 10 → C-16; 11 → C-46; 12 → C-36.
- Phần thao tác Playwright của lời dặn 5, 6, 7, 8 (chờ, locator, test độc lập, Page Object) → PW-02, PW-01, PW-05, PW-08.

### 2.3 Nhật ký AI #1–#24 (nguồn P: `docs/ai-log.md`) và bảng L1–L21 (nguồn P: `.claude/agents/qa-reviewer.md` mục 8)

| Mã kit | ai-log | L | Mã kit | ai-log | L |
|---|---|---|---|---|---|
| LC-01 | #1 | | LPW-01 | #2 | |
| LC-02 | #3 | | LPW-02 | #4 | |
| LC-03 | #6 | | LPW-03 | #5 | |
| LC-04 | #8 | L1, L7 | LPW-04 | #7 | |
| LC-05 | | L6 | LPW-05 | #9 | L2, L3 |
| LC-06 | | L8 | LPW-06 | #10 | L4, L5 |
| LC-07 | | L9 | LPW-07 | #11 | |
| LC-08 | | L10 | LPW-08 | #14 | L15 |
| LC-09 | | L11 | LPW-09 | | L14 |
| LC-10 | #12 | | LPW-10 | | L16 |
| LC-11 | #13 | L12 | LPW-11 | | L17 |
| LC-12 | #15 | | LPW-12 | #17 | |
| LC-13 | | L13 | LPW-13 | | L18 (+ `docs/audit-test-fail-l18.md`) |
| LC-14 | #21 | | LPW-14 | #20 | |
| LC-15 | #16 | L19 | LPW-15 | #19 | L20 (phần CRLF) |
| LC-16 | #18 | L20 (phần mong đợi) | | | |
| LC-17 | #22 | L21 | | | |
| LC-18 | #23 | | | | |
| LC-19 | #24 | | | | |

- Đủ 24 mục ai-log và 21 dòng L; L20 tách đôi vì gồm hai sự cố (ai-log #19 và #18).
- Thứ tự theo ngày xảy ra; dòng L không có ngày xếp theo feature (SD-101 → SD-102 → SD-103 → RB).

### 2.4 Các mục khác của P

| Mục nguồn P | Đích trong kit |
|---|---|
| `CLAUDE.md` "Cấu trúc", "Lệnh" | `tooling-web-api-playwright.md` §2, §3; dòng gộp PR → C-38 |
| `CLAUDE.md` "Bắt đầu chức năng mới" | điểm 1–4, 7 → `pipeline-web-api-playwright.md` §7; điểm 5 → PW-17, PW-18; điểm 6 → PW-06 |
| `CLAUDE.md` "Quy ước viết test" (7 điểm) | PW-01 → PW-07 |
| `CLAUDE.md` "Xử lý phát hiện của qa-reviewer" | C-24, C-26 |
| `CLAUDE.md` "Báo cáo tiến độ cho người dùng" | C-27 |
| `CLAUDE.md` "Quy ước tài liệu" | C-29 đến C-34; chi tiết `doc-standard-core.md` |
| `CLAUDE.md` "Git" | C-35 đến C-37, C-39 |
| `docs/chuan-mo-dau-tai-lieu.md` | `doc-standard-core.md` mục 1–7 |
| `docs/thuat-ngu.md` | `glossary-core.md` (Quy trình QA, Kỹ thuật thiết kế, Bug, AI agent, Git và CI); `glossary-web-api-playwright.md` (Automation và Playwright, API và máy chủ dùng chung) |
| `docs/ai-agent-workflow.md` mục 4, 5 | `pipeline-principles-core.md` mục 3, 2; bảng HITL cụ thể của mục 4 → `pipeline-web-api-playwright.md` §5.1 |
| `docs/ai-agent-workflow.md` mục 1, 2, 3, 6, 7, 8 | `pipeline-web-api-playwright.md` §1, 2, 3, 8.1, 12, 14 |
| `.claude/commands/qa-orchestrator.md` "Pipeline", "Bước 1–7", "HITL", "Vòng healer", "Resume", "Cách dùng" | `pipeline-web-api-playwright.md` §2, 4, 5, 8.2 |
| `.claude/commands/qa-orchestrator.md` "Review sau mỗi bước", "Khi không tái hiện được", "State", "Resume" | `pipeline-principles-core.md` mục 4–7 (nguyên tắc); lệnh và danh sách Resume ở orchestrator và `pipeline-web-api-playwright.md` |
| `docs/ke-hoach-kiem-thu.md` mục 1–12, phụ lục | `template-test-plan-core.md` (khung); mục 5 "Oracle" → C-09; mục 5.1 → C-16; mục 7 tạm dừng → `pipeline-principles-core.md` mục 8; mục 9 → `pipeline-principles-core.md` mục 1.1; mục 10 → C-23, C-27; phụ lục → `kickoff-checklist-core.md` mục 6; bản đã điền → `example-test-plan-web-api-playwright.md` |
| `docs/test-summary-report.md` | `template-test-completion-report-core.md` |
| `docs/ai-log.md` phần mở đầu, "Ghi chú" | `kickoff-checklist-core.md` mục 5 |
| `docs/audit-test-fail-l18.md` mục 3, 7 | LPW-13; PW-18 |
| `docs/learning/02`–`11` "Lỗi hay gặp", "Checklist" | `guide-automation-web-api-playwright.md` §9.1–9.8 |
| `docs/learning/02`–`11` "Ngoài thực tế" | `guide-automation-web-api-playwright.md` §12 |
| `.claude/agents/bug-reporter.md` mục 4 (test lại) | `pipeline-web-api-playwright.md` §9 |
| `.claude/agents/qa-reviewer.md` mục 1 ý 3 "Tự đếm lại" | C-14 |

### 2.5 Các mục của L

| Mục nguồn L | Đích trong kit |
|---|---|
| `MyHanhThem/yeu-cau-build-he-thong-qa.md` mục 0 | phiếu `setup-env-web-api-playwright.md` §1–6; C-30, C-39, C-41; `kickoff-checklist-core.md` mục 1 |
| mục 1 "Vai trò và mục tiêu" | `pipeline-web-api-playwright.md` §1; câu "Cách làm việc" → C-17 |
| mục 2 "Dùng lại khung có sẵn" | `kickoff-checklist-core.md` mục 3; `tooling-web-api-playwright.md` §6 |
| mục 3.1–3.4 (R1–R31) | mục 2.1 ở trên |
| mục 4 "Công nghệ và cấu trúc" | `tooling-web-api-playwright.md` §1, §2; câu "Cài gì thêm phải hỏi người trước" → C-44 |
| mục 5 (Bước 0–7) | `pipeline-web-api-playwright.md` §4; Bước 0 → `kickoff-checklist-core.md` mục 3; Bước 4 câu báo cáo theo QC → C-13 |
| mục 6 "Script và lệnh" | `tooling-web-api-playwright.md` §4 |
| mục 7 "Agent và orchestrator" | `pipeline-web-api-playwright.md` §3 cột "Không được"; `tooling-web-api-playwright.md` §7; agent |
| mục 8 "Tối ưu thời gian" | `pipeline-web-api-playwright.md` §13; ý 6 → C-14; ý 7 → `pipeline-principles-core.md` mục 6; ý 9 → C-35 |
| mục 9 "Định nghĩa xong" | `pipeline-web-api-playwright.md` §11; dòng ai-log → C-33 |
| `CLAUDE.md` "Nguyên tắc cốt lõi" | `pipeline-principles-core.md` mục 2 luật 1, mục 7 (bỏ chế độ bỏ qua HITL #2) |
| `CLAUDE.md` "Models được dùng" | `pipeline-principles-core.md` mục 1.2 (bí danh, không số phiên bản) |
| `.claude/commands/qa-orchestrator.md` lý do HITL #2, #3; `pipeline_version` | `pipeline-principles-core.md` mục 3, mục 7 |
| `.claude/agents/*.md`, `MyHanhThem/qa-reviewer.md`, `MyHanhThem/bug-reporter.md` | agent tương ứng |
| `MyHanhThem/cau-truc-code-playwright.md` | `tooling-web-api-playwright.md` §2 |
| `kb/q-and-a-archive.md` | khuôn kho tri thức: `pipeline-principles-core.md` mục 7 (tên thư mục theo P: `knowledge-base/`) |

### 2.6 Đề xuất bổ sung (ADD, TPL, AGT): đích trong kit

Theo kết luận soát QA (Nhận hoặc Sửa) và quyết định chủ kit 6, 15. Bảng 1: đích ở core; bảng 2: đích ở topic, agent; mục hoãn, bác ở `BACKLOG.md` của kit (ADD-01, ADD-09, TPL-04, AGT-02; ADD-24 đã nhận ở v0.1.0 sau soát). Trạng thái từng mã: mục 7.2.

| Mã | Đích | Hiệu lực |
|---|---|---|
| ADD-02 | `doc-standard-core.md` mục 9 (giữ `file:dòng`, thêm phiên bản soát, mốc bền) | Khuyến nghị |
| ADD-03 | C-15 | Khuyến nghị |
| ADD-04 | C-08 | Khuyến nghị |
| ADD-05 | C-42 | Khuyến nghị |
| ADD-06 | C-45; CK-CLOSE-03 | Khuyến nghị |
| ADD-07 | `pipeline-principles-core.md` mục 9; CK-CLOSE-01 đến CK-CLOSE-06 | Khuyến nghị |
| ADD-09 | `BACKLOG.md` của kit (soát QA chuyển PM, PM hoãn) | |
| ADD-10 | `pipeline-principles-core.md` mục 7 (bản QA sửa: không đặt hạn cố định) | Khuyến nghị |
| ADD-11 | `pipeline-principles-core.md` mục 7 | Khuyến nghị |
| ADD-12 | CK-CLOSE-04 (không vào file bài học) | Khuyến nghị |
| ADD-14 | C-46 (không vào file bài học) | Khuyến nghị |
| TPL-01 | `template-test-completion-report-core.md` | Khuyến nghị (khung P là Bắt buộc) |
| TPL-02 | thuật ngữ Session-based testing ở `glossary-core.md`; khuôn charter theo agent test-design (quyết định 15: không thêm file mẫu) | Khuyến nghị |
| AGT-01 | không thêm agent; người lập khác người soát ở `template-test-completion-report-core.md`, CK-CLOSE-05 | Khuyến nghị |

Mục có đích ở topic hoặc agent:

| Mã | Đích | Hiệu lực |
|---|---|---|
| ADD-15, 16, 17, 18, 19, 31, 32 | thuật ngữ ở `glossary-web-api-playwright.md`; quy tắc ở các dòng dưới | Khuyến nghị |
| ADD-08, ADD-25 | `pipeline-web-api-playwright.md` §9 (luồng test lại và hồi quy; chọn hồi quy theo phân tích ảnh hưởng, SQ-D01); `qa-orchestrator.md` | Khuyến nghị |
| ADD-24 | C-05; `starter/scripts/run-tests.mjs` ghi `code_hash`, `build-rtm.mjs` báo Lỗi khi lệch (`tooling-web-api-playwright.md` §4) | Bắt buộc (C-05, L R9) |
| ADD-15 → ADD-19 | PW-28 → PW-32 (ADD-17 một phần: tag `@mock` và luật RTM ở `BACKLOG.md` của kit) | Khuyến nghị |
| ADD-20, ADD-21 (gộp ADD-13), ADD-22, ADD-23 | PW-33, PW-34, PW-35, PW-36; `guide-automation-web-api-playwright.md` §13 | Khuyến nghị |
| ADD-26 | `pipeline-web-api-playwright.md` bước 4 điều kiện vào; agent executor-playwright "Phase 0" | Khuyến nghị |
| ADD-27 | nhãn `env-issue`, `spec-gap` ở agent executor-playwright; RTM đọc nhãn qua `run-results/labels.json` | Khuyến nghị |
| ADD-28 | PW-21; agent executor-playwright | Khuyến nghị |
| ADD-29, ADD-30 | agent healer-playwright | Khuyến nghị |
| ADD-31 | PW-37; CK-API-08 (API3, API5; API4, API6, API9 ở `BACKLOG.md` của kit) | Khuyến nghị |
| ADD-32 | PW-38 | Khuyến nghị |
| ADD-33 | CK-SG-13 | Khuyến nghị |
| ADD-34, TPL-02 | agent test-design mục "Khám phá theo phiên (charter)"; CK-TD-10 | Khuyến nghị |
| ADD-35 | agent bug-reporter (bug API) | Khuyến nghị |
| TPL-03 | CK-CI-01; `guide-automation-web-api-playwright.md` §13.5 | Khuyến nghị |

Đề xuất core của hướng dẫn QA v0.2 (`K-01` → `K-12`, nghĩa ở mục 7.5), nhận theo quyết định chủ kit 24; cụm 8-0 phần A làm, trừ K-11 (phần B):

| Mã | Đích | Hiệu lực |
|---|---|---|
| K-01 | mục 1: dòng B; nguồn O của từng topic do cụm topic ghi khi trích | K |
| K-02 | C-47 (gồm luật RoE trước request bảo mật, theo quyết định 25, 30); luật payload: quy tắc của topic `security-web-api` (`BACKLOG.md` của kit) | Bắt buộc |
| K-03 | C-48; PW-07 trỏ C-48 | Bắt buộc |
| K-04 | C-49 | Khuyến nghị |
| K-05 | `doc-standard-core.md` mục 8 (mã của chuẩn ngoài); LC-20 | Khuyến nghị |
| K-06 | C-42 (công cụ tự gửi dữ liệu ra ngoài) | Khuyến nghị |
| K-07 | C-05 (phiên bản hệ thống được test, cấu hình đo) | Khuyến nghị (phần thêm) |
| K-08 | `pipeline-principles-core.md` mục 3 (ít nhất bốn cổng theo quyết định 30; topic thêm, không bỏ) | K |
| K-09 | `pipeline-principles-core.md` mục 11 | Khuyến nghị |
| K-10 | LC-20 → LC-24; dòng **Lặp lại** ở LC-17, LPW-15; `doc-standard-core.md` mục 12 Bắt buộc | theo quy ước bài học |
| K-11 | agent chung, `checklist-<topic>.md` (cụm 8-0 phần B) | Khuyến nghị |
| K-12 | `glossary-core.md` nhóm "Kết quả không tất định"; `template-test-plan-core.md` mục 5.2, 6.1 | Khuyến nghị |

### 2.7 Thuật ngữ của bản gom

- 48 thuật ngữ nhóm Quy trình QA (25), Kỹ thuật thiết kế test case (5), Bug (8), AI agent (10) và 17 thuật ngữ nhóm Git và CI: [glossary-core.md](glossary-core.md), giữ đủ.
- 35 thuật ngữ nhóm Automation và Playwright (22), API và máy chủ dùng chung (13): `glossary-web-api-playwright.md`, giữ đủ (máy đếm: 100/100 thuật ngữ của bản gom có mặt).

### 2.8 Bài học của đồ án W (đồ án đầu tiên dựng từ kit)

| Bài học | Nội dung | Đích trong kit |
|---|---|---|
| 1 | `qa-targets.json` không có ví dụ; phần tử là chuỗi URL thì lỗi khó hiểu | Code mẫu: khoá `_example_targets`, `loadTargets` báo chỉ số và dạng đúng; tooling mục 6 |
| 2 | Khuôn trạng thái của lệnh điều phối ghi cứng phiên bản kit | Nhãn phiên bản kit (`vX.Y.Z` hay `-dev+sha7[.dirty]`) ở `pipeline-principles-core.md` mục 7; `<vX.Y.Z>` ở lệnh của topic và khung bản đồ; `kickoff-copy.mjs` điền và in; K17, K21; CK-KICKOFF-07, 12, 13 |
| 3 | Tên gói `<ten-do-an>` không được thay lúc copy | `kickoff-copy.mjs --name`; K21; CK-KICKOFF-07; tooling mục 6 |
| 4 | Thuộc tính test id sai chỉ lộ khi khám phá chờ hết giờ | Smoke thuộc tính test id ở `tests/seed.spec.ts`; PW-12; phiếu setup-env; pipeline web bước 0; LPW-16 |
| 5 | Bảng "Tiếp nhận" của `q-and-a.md` theo khuôn cũ | Không đổi: khuôn hiện tại đã đúng; ghi chú chuyển đổi khi nâng kit hoãn ở BL-43 (chỉ ở kit) |
| 6 | Khám phá SPA tốn khoảng 65 request mỗi phiên mới | Pipeline web bước 1 ý 6; LPW-17 |
| 7 | Hệ thống không khoá tài khoản như ticket: bug thật, oracle giữ theo ticket | Không đổi: C-48 đã đúng |
| 8 | Ngân sách request không tách khám phá với lần chạy chính thức | `pipeline-principles-core.md` mục 3.2 ý "Phạm vi"; phiếu setup-env; PW-24; LPW-17; khung `intake.md` mục 6 và phiếu HITL #0 của pipeline web (BL-36) |
| 9, 14 | script-gen cần chạy thử để bắt xanh giả; số lần chạy thử trước lần chạy chính thức quá nhiều | [pipeline-principles-core.md](pipeline-principles-core.md) mục 6 (ý chung); PW-39; agent script-gen-playwright; pipeline web bước 3; CK-SG-17; LPW-18; bài học 14 ý 2 (lần chạy thử thay lần chạy chính thức) bác ở BL-42 (chỉ ở kit) |
| 10 | TC đoán nơi lưu token | PW-42; pipeline web bước 2 |
| 11 | Máy kiểm tài liệu báo lỗi cho TC `draft` chưa có test | `check-docs.mjs` kiểm 4: cảnh báo; tooling mục 4 |
| 12 | Nhóm cần một worker bị skip ở lần chạy chính thức, RTM cảnh báo sai số test | `--serial` của `run-tests.mjs`, `run-evidence.mjs`; `scope` của lần chạy có `--grep-invert`; RTM so theo TC id; PW-20; CK-EXEC-12; LPW-21 |
| 13 | Đọc thông báo của lần gửi trước; token giả với điều hướng hash | PW-40, PW-41; CK-SG-15, 16; LPW-19, LPW-20 |
| 15 | Tài liệu sinh từ khung đọc như ghi chú cá nhân hay lời dặn agent: câu nhắc việc, chữ hẹn theo bước, mã dày đặc | [doc-standard-core.md](doc-standard-core.md) mục 15; mục "Lịch sử thay đổi" ở mọi khung tài liệu; PW-42 và agent test-impl, script-gen-playwright (mục "Giá trị quan sát trên hệ thống"); CK-FINAL-05; K20, K24; `check-docs.mjs` kiểm 11 |
| 16 | Tài liệu chỉ ghi địa chỉ cục bộ của hệ thống được test, người đọc không mở được | [doc-standard-core.md](doc-standard-core.md) mục 15 quy tắc 6; hai dòng ở khung `intake.md`, kế hoạch test, báo cáo hoàn tất, requirement, `CLAUDE.md` của đồ án; phiếu HITL #0 của pipeline web |
| 17 | Sửa chú thích trong `tests/` làm kết quả hết hiệu lực | [pipeline-principles-core.md](pipeline-principles-core.md) mục 6 (ý chung); PW-20 (sau lần chạy chính thức chỉ sửa có giao việc của bước 5, 6, kèm lần chạy lại); thông báo của RTM; tooling mục 4 |
| 18 | Cổng HITL ủy quyền cho agent không có hạn và chỗ ghi xác nhận của chủ đồ án | [pipeline-principles-core.md](pipeline-principles-core.md) mục 3 ý "Ủy quyền cổng", 12.3; bảng "Cổng ủy quyền" của khung `q-and-a.md`; chủ đồ án ở `glossary-core.md`, phiếu setup-env; khung kế hoạch test, báo cáo hoàn tất; pipeline web mục 11; CK-FINAL-06 |

- Bài học 2, 15, 16, 18 thuộc chuẩn tài liệu và khung, đưa về kit ở đợt riêng (`CHANGELOG.md` mục "Bài học đồ án W: chuẩn tài liệu và khung", chỉ ở kit); bài học 8 phần khung `intake.md` (dòng giới hạn request của lần chạy chính thức) cũng ở đợt đó.

### 2.9 Nguồn O của topic `security-web-api` (đọc 2026-12-19)

| Nguồn | Trang | Dùng ở |
|---|---|---|
| OWASP API Security Top 10 2023 | https://owasp.org/API-Security/editions/2023/en/0x11-t10/ (chuyển tới api-security.owasp.org) | SEC-07, SEC-10; glossary; khung TC phân quyền ở tooling của topic mục 6 |
| OWASP WSTG v4.2 (bản ổn định; v5.0 đang viết; CC BY-SA 4.0) | https://owasp.org/www-project-web-security-testing-guide/ , https://wstg.owasp.org/v4.2/ (WSTG-ATHZ-04, WSTG-INPV-01) | SEC-03, SEC-07, SEC-10 |
| ZAP (Apache-2.0): Docker, Baseline Scan, API Scan, Full Scan | https://www.zaproxy.org/docs/docker/about/ , https://www.zaproxy.org/docs/docker/baseline-scan/ , https://www.zaproxy.org/docs/docker/api-scan/ , https://www.zaproxy.org/docs/docker/full-scan/ | SEC-02, SEC-04, SEC-05, SEC-12; tooling mục 4; `run-zap.mjs` |
| ZAP: Automation Framework, job activeScan, giấy phép | https://www.zaproxy.org/docs/automate/automation-framework/ , https://www.zaproxy.org/docs/desktop/addons/automation-framework/job-ascan/ , https://github.com/zaproxy/zaproxy | SEC-04; tooling mục 1 |
| Docker Desktop networking (`host.docker.internal`) | https://docs.docker.com/desktop/features/networking/networking-how-tos/ | SEC-02; tooling mục 4 |
| OWASP Juice Shop (MIT): repo, trang dự án, hướng dẫn chính thức (chạy, luật chơi) | https://github.com/juice-shop/juice-shop , https://owasp.org/www-project-juice-shop/ , https://pwning.owasp-juice.shop/companion-guide/latest/part1/running.html , https://pwning.owasp-juice.shop/companion-guide/latest/part1/rules.html | SEC-13, SEC-15; setup-env; khung RoE |
| FIRST CVSS v4.0 Specification Document (v1.2, 2024-06-18) | https://www.first.org/cvss/v4-0/specification-document | SEC-09; glossary |

- Chỉ ghi điều đã đọc trên các trang này; trang chính thức của Juice Shop không ghi nguyên chữ "chỉ chạy cục bộ": lý do chạy cục bộ trong kit dựa trên mô tả "insecure", lệnh chính thức chỉ mở cổng trên `127.0.0.1` và luật một người dùng một máy chủ (setup-env của topic).
- Juice Shop và ZAP không đi kèm kit hay đồ án: chỉ ghi tên ảnh Docker, digest và link.

### 2.10 Bài học của đồ án S (đồ án bảo mật đầu tiên dựng từ kit)

| Bài học | Nội dung | Đích trong kit |
|---|---|---|
| 1 | Code mẫu mang sẵn kết luận về lỗ hổng của hệ thống mẫu, oracle mất độc lập | Code mẫu của topic bảo mật: bỏ spec mẫu, `KNOWN_VULNS` rỗng kèm `closeKnown()`; khung TC phân quyền ở tooling của topic mục 6; LSEC-01 |
| 2 | RTM không nhận lần chạy API thiếu `--include-full` dù spec không có test `@full` | `scopeOf` của `run-summary.mjs` chỉ tính tag mà spec có; tooling web mục 4; BL-49 nhận cùng đợt (lần chạy bằng chứng bỏ `@bad-login`) |
| 3 | Khuôn `alerts.csv` thiếu trạng thái cho cảnh báo đúng mà không vi phạm SR và cảnh báo Informational | SEC-05; pipeline bảo mật mục 2.2, 6.1; tooling của topic mục 5; agent executor-zap |
| 4 | TC loại quét phải có AC và tự viết `manual-*.json` | Pipeline bảo mật bước 2, 4z; khuôn `manual-<UTC>.json` ở tooling của topic mục 5; agent executor-zap. Script không tự ghi file: kết quả chỉ có sau khi xác minh cảnh báo |
| 5 | Bảng phủ chuẩn phải lập tay | `build-rtm.mjs` bảng "Theo mã chuẩn" từ cột `tags`; tooling web mục 4; pipeline bảo mật bước 7 |
| 6 | `run-zap.mjs` không có `--official`, ngược quy ước của `test:run` | `run-zap.mjs` đòi đúng một trong `--official`, `--draft`; tooling của topic mục 3, 4; executor-zap; lệnh điều phối |
| 7 | README bằng chứng API hứa request / response từng bước mà bảng trống | `evidence.api()`, `maskSecrets()` ở `tests/utils/evidence.ts`; câu "Nội dung" của mục lục; tooling web mục 4 |
| 8 | SEC-11 không có máy kiểm | `run-zap.mjs` chạy ZAP với `-silent`, `run.json` ghi `zapOptions`; SEC-11; tooling của topic mục 4; tách mạng container hoãn ở BL-55 (chỉ ở kit) |
| 9 | Spider đi theo `robots.txt` vào khu vực lời giải | LSEC-03; mẫu dòng `OUTOFSCOPE` ở `rules.tsv`; tooling của topic mục 6; executor-zap |
| 10 | Quét thụ động có âm tính giả | LSEC-02; SEC-05, SEC-06 (lớp không 5xx); pipeline bảo mật bước 2; khung TC |
| 11 | Đưa test nhiều endpoint vào danh sách bug đã biết mà chưa đổi nhãn phần đúng | LPW-22; PW-18; CK-DEF-08 (checklist web mục 6); pipeline bảo mật bước 6 |
| 12 | Đổi ký tự cuối của chữ ký base64url | LPW-23; PW-41; CK-SG-16; pipeline bảo mật bước 3 |
| 13 | Không có helper giới nhịp và đếm request theo RoE | Hoãn ở BL-53 (chỉ ở kit) |
| 14 | Mong đợi hẹp hơn câu trả lời đã duyệt lộ ở lần chạy thử, chưa có luồng sửa | [pipeline-principles-core.md](pipeline-principles-core.md) mục 3.1; dòng **Lặp lại** của LC-16; pipeline bảo mật bước 3 |
| 15 | Hai chỗ xếp `security-requirements.md` vào hai bước khác nhau | Phiếu setup-env của topic mục 5 (bước 1) |
| 16 | Một request đọc phiên bản trước HITL #0 | [template-intake-core.md](template-intake-core.md) ý 9; phiếu setup-env và pipeline bảo mật bước 0a |
| 17 | Code mẫu không có `.gitattributes` | `.gitattributes` ở code mẫu của topic nền; tooling web mục 6; README code mẫu |
| 18 | Kiểm âm của seed không chạy được bằng chỉ đổi `BASE_URL` | Pipeline web và bảo mật bước 0 (lệnh đủ biến) |
| 19 | Máy kiểm tài liệu không đọc file riêng của topic bảo mật | Hoãn ở BL-54 (chỉ ở kit) |
| 20 | Review của bước đầu cần `Phiên bản soát` khi repo chưa có commit | Agent qa-reviewer nguyên tắc 14; [doc-standard-core.md](doc-standard-core.md) mục 9 (`trước commit đầu`) |
| 21 | AC và câu SR lặp nhau vì máy kiểm chỉ đọc AC | Hoãn ở BL-56 (chỉ ở kit) |
| 22 | Máy kiểm đích và `run-zap.mjs` chạy đúng ngay lần đầu | Không đổi |
| 23 | Báo cáo hoàn tất không có chỗ ghi phần chưa phủ và điều kiện để phủ; đồ án mỏng (một feature) khó cho người đọc thấy phạm vi còn lại | [template-test-completion-report-core.md](template-test-completion-report-core.md) mục 9 "Cải tiến trong tương lai", dòng "Đợt sau" của mục 8, cách dùng ý 9 |

- Mọi phần thêm từ nguồn S có hiệu lực Khuyến nghị; chi tiết lỗ hổng của hệ thống được test ở lại đồ án.

### 2.11 Nguồn O của topic `performance-k6` (đọc 2026-12-23)

| Nguồn | Trang | Dùng ở |
|---|---|---|
| k6 (AGPL-3.0): thresholds, checks | https://grafana.com/docs/k6/latest/using-k6/thresholds/ , https://grafana.com/docs/k6/latest/using-k6/checks/ | PF-05, PF-08, PF-10; glossary |
| k6: executors, open and closed models, `constant-arrival-rate`, `ramping-arrival-rate` | https://grafana.com/docs/k6/latest/using-k6/scenarios/executors/ , https://grafana.com/docs/k6/latest/using-k6/scenarios/concepts/open-vs-closed/ | PF-15; khung mô hình tải mục 4; pipeline mục 2.4 |
| k6: metrics reference, dropped iterations | https://grafana.com/docs/k6/latest/using-k6/metrics/reference/ , https://grafana.com/docs/k6/latest/using-k6/scenarios/concepts/dropped-iterations/ | PF-07, PF-09; glossary |
| k6: custom summary, test lifecycle, tags, `SharedArray` | https://grafana.com/docs/k6/latest/results-output/end-of-test/custom-summary/ , https://grafana.com/docs/k6/latest/using-k6/test-lifecycle/ , https://grafana.com/docs/k6/latest/using-k6/tags-and-groups/ , https://grafana.com/docs/k6/latest/javascript-api/k6-data/sharedarray/ | PF-03, PF-10, PF-12, PF-14 |
| k6: test types (smoke, load, stress, soak, spike, breakpoint) | https://grafana.com/docs/k6/latest/testing-guides/test-types/ | PF-02, PF-15; pipeline mục 2.4 |
| k6: mã thoát 99 (trang tài liệu mã thoát trả 404), release notes v2.0.0 → v2.4.0, giấy phép | https://github.com/grafana/k6/blob/v2.4.0/errext/exitcodes/codes.go , https://github.com/grafana/k6/releases , https://github.com/grafana/k6 | PF-05; agent script-gen-k6, executor-k6; tooling của topic |
| QuickPizza v0.15.32 (Apache-2.0): README, làm chậm và làm lỗi, metric, cơ sở dữ liệu, OpenAPI | https://github.com/grafana/quickpizza/tree/v0.15.32 (`README.md`, `docs/inject-errors.md`, `docs/metrics.md`, `docs/configure-database.md`, `quickpizza-openapi.yaml`) | setup-env; PF-05, PF-09; tooling của topic |
| ISTQB CT-PT v1.0 (2018), PDF đọc mục 1.1, 4.2.4, 4.2.5, 4.4 | https://istqb.org/certifications/certified-tester-performance-testing-ct-pt/ | PF-04; khung mô hình tải; glossary |
| J. D. C. Little, "A Proof for the Queuing Formula: L = λW", Operations Research 9(3), 1961 | https://fisherp.mit.edu/wp-content/uploads/2020/05/ContentServer.pdf | khung mô hình tải mục 4; glossary |
| Google SRE Book chương 3 "Embracing Risk", chương 4 "Service Level Objectives" | https://sre.google/sre-book/embracing-risk/ , https://sre.google/sre-book/service-level-objectives/ | glossary (SLI, SLO, SLA, ngân sách lỗi); pipeline bước 1 |
| J. Nielsen, "Response Times: The 3 Important Limits" (1993, cập nhật 2014) | https://www.nngroup.com/articles/response-times-3-important-limits/ | PF-01 (mốc thời gian phản hồi làm giả định có trích dẫn); setup-env mục 4 |
| Ảnh PostgreSQL, chính sách phiên bản | https://hub.docker.com/_/postgres , https://www.postgresql.org/support/versioning/ | setup-env; `docker-compose.yml` của code mẫu |

- Chỉ ghi điều đã đọc trên các trang này; trang k6 bản `latest` không ghi số phiên bản, đối chiếu bằng release notes tới v2.4.0. Mã thoát 99 kiểm qua mã nguồn và release notes, không qua trang tài liệu.
- Nhận định của hướng dẫn QA v0.2 mục 4 đã sửa theo trang chính thức: `dropped_iterations` rơi về sau thường do hệ thống chậm đi, không chỉ do máy tạo tải; breakpoint "chỉ môi trường riêng" là luật của kit; `teardown()` không chạy khi `setup()` lỗi.
- Script k6 mẫu trong repo QuickPizza không đọc, không chép (giữ oracle và script độc lập). QuickPizza, k6, PostgreSQL không đi kèm kit hay đồ án: chỉ ghi tên ảnh, digest và link.

### 2.12 Bài học của đồ án H (đồ án hiệu năng đầu tiên dựng từ kit)

| Bài học | Nội dung | Đích trong kit |
|---|---|---|
| 1 | Khuôn `nfr.csv` cho ví dụ một dòng nhiều hình; `build-slo` gộp mọi lần hợp lệ của NFR nên một lần stress hỏng làm kết luận ở tải mong đợi thành "chưa kết luận" | PF-16; LPF-03; khuôn `nfr.csv` ở tooling của topic mục 5; khung mô hình tải; `check-k6` cảnh báo dòng đã duyệt chấm hơn một hình; CK-PF-17; pipeline của topic bước 1 |
| 2 | Mỗi hình có NFR cần ca đối chứng cùng hình | PF-16; khuôn `scenarios.csv` (ca đối chứng của hình soak) ở tooling mục 5; pipeline của topic bước 2 |
| 3 | Ngân sách một lần cho stress, spike, soak trái luật ≥ 3 lần | PF-16 (≥ 3 lần hay quan sát 1 lần, chốt ở HITL #2); phiếu setup-env mục 4; khung mô hình tải mục 5; pipeline của topic bước 2, mục 11. Nhãn "quan sát (1 lần)" in riêng ở `slo.md` hoãn ở BL-61 (chỉ ở kit) |
| 4 | `maxVUs` "dư" không đủ để đo tới ngưỡng của chính hình đó | Khung mô hình tải mục 4 (`maxVUs`, RAM của k6); LPF-04; CK-PF-18 |
| 5 | Dữ liệu có trần bị chạm giữa lần chạy, phát hiện muộn | Khung mô hình tải mục 3, 4 (trần dữ liệu, câu hỏi nạp trước hay chấp nhận); LPF-05; CK-PF-18 |
| 6 | Ca đối chứng nháp chạy không `--control` phải suy ra là đỏ đúng | Pipeline của topic bước 3; dòng "Ca đối chứng nháp" ở tooling mục 4; agent script-gen-k6 đã có lệnh đúng, không đổi |
| 7 | Không có số đo tải nền của máy (container khác) | Code mẫu: `run-k6.mjs` ghi `host_before`, `host_after` (`hostSnapshot`, `parseHostSnapshot` ở `scripts/lib/docker.mjs`, test đơn vị); tooling mục 4, 5 |
| 8 | Suy giảm khi chạy lâu không đọc được từ số đo | Code mẫu: tag `phase` (`phaseOf` ở `k6/lib/config.js`) trong hành trình mẫu; `build-slo` mục "Theo phần của lần chạy" cho hình soak; test đơn vị; tooling mục 4 |
| 9 | Bảng "Cổng ủy quyền" không có tên cho cổng riêng của topic | [pipeline-principles-core.md](pipeline-principles-core.md) mục 3 ý "Ủy quyền cổng"; khung `q-and-a.md` ở [template-intake-core.md](template-intake-core.md); bảng cổng của pipeline hiệu năng mục 5.1 (`Pre-flight`) |
| 10 | `intake.md` viết trước khi copy kit trỏ commit và file chỉ có ở kit | LC-25; [template-intake-core.md](template-intake-core.md) ý 10; agent intake (trích nguồn) |
| 11 | Phiếu setup-env điền ở bản copy không có cách làm rõ | CK-KICKOFF-02; mục "Cách điền" của phiếu setup-env topic hiệu năng và bảo mật. Cờ điền phiếu của `kickoff-copy.mjs` hoãn ở BL-62 (chỉ ở kit) |
| 12 | Luật 11 của máy kiểm tài liệu báo chữ hẹn theo bước ở biên bản soát | Code mẫu: `check-docs.mjs` luật 11 bỏ qua `reviews/` như máy kiểm của topic web; test đơn vị. Phần tiêu đề không đổi: luật đã bỏ qua dòng tiêu đề |
| 13 | Kit không nói `canary-abort`, `load-not-delivered` ở stress, spike là câu trả lời hay lỗi môi trường | Pipeline của topic mục 6.1; tooling mục 4 (sau bảng kết cục) |
| 14 | Máy quét bí mật báo dữ liệu test của code mẫu | LC-26; code mẫu: token giả dựng lúc chạy ở test đơn vị; `tools/check-kit.mjs` K5 báo chuỗi giống khoá gán cho tên bí mật (chỉ ở kit); tooling mục 4 (lệnh quét, cách xử lý dương tính giả) |
| 15 | Spike bỏ iteration gần bằng số VU khởi tạo giữa chừng, không tách được nguyên nhân | Khung mô hình tải mục 4 (`preAllocatedVUs` theo nhịp đỉnh × W ở ngưỡng); LPF-04; pipeline mục 6.1. Ghi thời điểm bỏ iteration vào `run-<UTC>.json` hoãn ở BL-63 (chỉ ở kit) |
| 16 | Log ứng dụng mất khi lần chạy chính thức sau xoá container | Code mẫu: `run-k6.mjs` ghi `app_log` (`logSummary` ở `scripts/lib/run-record.mjs`, test đơn vị); tooling mục 4, 5 |
| 17 | Chờ review là phần dài nhất ngoài lần chạy | [pipeline-principles-core.md](pipeline-principles-core.md) mục 4.4 (gộp lượt 2 vào lượt soát kế tiếp, ba điều kiện; luật lượt 2 giữ nguyên) |
| 18 | Test của code mẫu đòi độ phủ mẫu `docker stats` phụ thuộc tốc độ máy, CI đỏ ở runner chung | Code mẫu: `tests/unit/run.test.mjs` bỏ ngưỡng 45 %, giữ kiểm độ trải mốc thời gian |

- Mọi phần thêm từ nguồn H có hiệu lực Khuyến nghị; bài học 1 → 8, 13, 15 riêng topic hiệu năng; 9, 10, 11, 14, 17 chung (core, khung, máy kiểm của kit; quyết định chủ kit 34); số đo của hệ thống được test ở lại đồ án.

### 2.13 Nguồn O của topic `database-sql` (đọc 2026-12-23)

| Nguồn | Trang | Dùng ở |
|---|---|---|
| PostgreSQL: chính sách phiên bản (18.7 hỗ trợ tới 2030-11-14; 19 ra 2026-11-19) | https://www.postgresql.org/support/versioning/ | DB-01; setup-env; tooling của topic |
| PostgreSQL 18 mục 13.2 mức cô lập (Read Uncommitted chạy như Read Committed; sequence không rollback) | https://www.postgresql.org/docs/18/transaction-iso.html | DB-01, DB-06, DB-17; glossary |
| PostgreSQL 18 mục 13.5 xử lý lỗi tuần tự hoá (`40001`, chạy lại cả giao dịch, có thể chạy lại `40P01`); phụ lục mã lỗi | https://www.postgresql.org/docs/18/mvcc-serialization-failure-handling.html , https://www.postgresql.org/docs/18/errcodes-appendix.html | DB-06; glossary |
| PostgreSQL 18 mục 13.3 khoá tường minh (13.3.4 deadlock, chờ khoá vô hạn khi không có deadlock) | https://www.postgresql.org/docs/18/explicit-locking.html | DB-06, DB-07; glossary |
| PostgreSQL 18 mục 5.5 ràng buộc (`UNIQUE` và `NULL`, khoá ngoại không tự có chỉ mục bên con) | https://www.postgresql.org/docs/18/ddl-constraints.html | CK-DB-02; glossary |
| PostgreSQL 18 mục 21.2 thuộc tính vai, mục 5.8 quyền, `GRANT` | https://www.postgresql.org/docs/18/role-attributes.html , https://www.postgresql.org/docs/18/ddl-priv.html , https://www.postgresql.org/docs/18/sql-grant.html | DB-02; setup-env |
| PostgreSQL 18 `CREATE DATABASE`, mục 22.3 template database (không kết nối khác lúc sao, `IS_TEMPLATE`, `ALLOW_CONNECTIONS`, không chạy trong khối giao dịch) | https://www.postgresql.org/docs/18/sql-createdatabase.html , https://www.postgresql.org/docs/18/manage-ag-templatedbs.html | DB-15, DB-16; glossary |
| PostgreSQL 18 `EXPLAIN`, mục 14.1 (`ANALYZE` chạy thật câu lệnh) | https://www.postgresql.org/docs/18/sql-explain.html , https://www.postgresql.org/docs/18/using-explain.html | pipeline của topic bước 1; glossary |
| psycopg 3.3.10 (LGPL-3.0): giao dịch, tham số (mục "Danger: SQL injection"), lỗi (`SerializationFailure`, `DeadlockDetected`) | https://www.psycopg.org/psycopg3/docs/basic/transactions.html , https://www.psycopg.org/psycopg3/docs/basic/params.html , https://www.psycopg.org/psycopg3/docs/api/errors.html | DB-06, DB-08, DB-16; LDB-01; tooling của topic |
| pytest 9.2.0 (MIT): fixture (phạm vi, `yield`, `conftest.py`), marker | https://docs.pytest.org/en/stable/how-to/fixtures.html , https://docs.pytest.org/en/stable/how-to/mark.html , https://docs.pytest.org/en/stable/license.html | DB-16; tooling của topic |
| Pagila `pagila-v4.1.2` (PostgreSQL License), commit `6ea53f8`: README, `LICENSE.txt`, `pagila-schema.sql`, `pagila-data.sql` | https://github.com/devrimgunduz/pagila | DB-13; setup-env; template-casebook |
| Trang giấy phép Sakila (hai file SQL theo New BSD, tài liệu không theo giấy phép mở) | https://dev.mysql.com/doc/sakila/en/sakila-license.html | DB-13 |
| Chinook `v1.4.5` (MIT): `LICENSE.md`, README, asset `Chinook_PostgreSql.sql` | https://github.com/lerocha/chinook-database | DB-12, DB-13; setup-env; template-casebook |
| Ảnh `pgvector/pgvector:1.0.0-pg18` (PostgreSQL 18.7 kèm pgvector 1.0.0), ghim digest | https://hub.docker.com/r/pgvector/pgvector | setup-env; `docker-compose.yml` của code mẫu |
| pgTAP v1.3.4 (giấy phép kiểu PostgreSQL License), chưa thử | https://github.com/theory/pgtap | tooling của topic (Khuyến nghị); `BACKLOG.md` (chỉ ở kit) |
| ISTQB CTFL v4.0.1 mục 4.2.1 → 4.2.4; danh sách chứng chỉ (không có chứng chỉ về CSDL) | https://www.istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf , https://istqb.org/certifications/ | pipeline của topic bước 2; CK-DB-02; README của topic |
| ISO/IEC 25012:2008 (chỉ tên, năm; không đọc nội dung chuẩn) | https://webstore.iec.ch/en/publication/11246 | glossary; README của topic |
| GitHub Docs: PostgreSQL service container (runner Linux, health check; ví dụ không ghim ảnh) | https://docs.github.com/en/actions/tutorials/use-containerized-services/create-postgresql-service-containers | pipeline của topic mục 12; CI của code mẫu |

- Trích tài liệu PostgreSQL bằng đường `/docs/18/`, không `/docs/current/` (đã trỏ bản 19 từ 2026-11-19); chọn bản 18 vì Pagila cần bản ≥ 18 và bản 18 còn hỗ trợ.
- Nhận định của hướng dẫn QA v0.2 mục 5 và PM v0.2 mục 2.3 đã sửa theo trang chính thức: giấy phép Pagila (PostgreSQL License từ 4.1.2), trigger `last_updated` không có trên `payment`, Pagila cần extension pgvector và vai `postgres`, Chinook xoá và tạo lại CSDL ở đầu script, tên bảng Chinook viết thường, thêm `40P01` và timeout, nguồn psycopg cho DB-08.
- Dữ liệu mẫu và ảnh không đi kèm kit hay đồ án: chỉ ghi URL ghim, SHA-256, digest. Không chép mô tả hay sơ đồ từ trang tài liệu Sakila. Nhận định giấy phép là đọc văn bản giấy phép, không phải tư vấn pháp lý.

## 3. Sổ xung đột đã giải

Mỗi dòng: chủ đề, hai bên kèm file:dòng của nguồn, bên được chọn, lý do. Thứ tự ưu tiên P → L → O; quyết định chủ kit (K) thắng cả hai; quy tắc topic thắng quy tắc core.

| # | Chủ đề | Bên 1 | Bên 2 | Chọn | Lý do |
|---|---|---|---|---|---|
| 1 | Cách ghi câu trả lời HITL #1 | nguồn P: `.claude/agents/test-design.md:94-108`: bảng có cột Trả lời | L `MyHanhThem/yeu-cau-build-he-thong-qa.md:68` (R14): `### Qn.` + `**Trả lời:**` | P | Ưu tiên P; giữ phần "gom một lần, có context, đề xuất, ảnh hưởng" của R14; câu trả lời dài đưa chi tiết xuống dưới bảng (C-19) |
| 2 | Bỏ qua HITL #2 | nguồn P: `docs/ai-agent-workflow.md:89`, `qa-orchestrator.md`: không có chế độ bỏ | L `CLAUDE.md:20`: "HITL #2 có thể skip với approve-all mode" | P | HITL #2 là chỗ duy nhất duyệt phạm vi trước khi đầu tư automation (chính L ghi ở `.claude/commands/qa-orchestrator.md:122`) |
| 3 | File câu hỏi | P `test-design.md:94`: một file `q-and-a.md` | L `CLAUDE.md:45`, `.claude/agents/test-design.md:17`: `internal-question.md` riêng | P | Ưu tiên P; R14 cũng chống hai file câu hỏi trùng (LC-03) |
| 4 | Healer gặp timeout | nguồn P: `.claude/agents/healer.md:26`, `CLAUDE.md:73`: không tăng chờ, chờ đúng điều kiện | nguồn L: `.claude/agents/healer.md:30`: "cần tăng timeout" | P | Trái lời dặn 5; áp ở agent healer-playwright (cụm agent) |
| 5 | Healer sửa expected | P `healer.md:35`: không bao giờ | L `healer.md:124`: "trừ khi rõ ràng là test viết sai logic" | P | Expected sai đi đường riêng (dòng 14) |
| 6 | Số bước, số agent | P `CLAUDE.md:7`: 6 agent theo bước + qa-reviewer | L `CLAUDE.md:9-15`: 5 agent | P | Ưu tiên P, đã chạy 5 feature |
| 7 | Thư mục kiến thức | P `qa-orchestrator.md:67,105`: `knowledge-base/` | L `CLAUDE.md:60`: `kb/` | P | Ưu tiên P (L `yeu-cau…md:114` cũng dùng `knowledge-base/`) |
| 8 | Định danh tác giả commit | P `CLAUDE.md:123`: một tác giả cố định | L `yeu-cau…md:90` (R25): "đúng như mục 0" | Chung | Quy tắc không ghi tên; định danh đặt trong `CLAUDE.md` của đồ án (C-37, khung ở `kickoff-checklist-core.md` mục 4) |
| 9 | Dòng `Co-Authored-By` | P `CLAUDE.md:123`: **Không** thêm | L `yeu-cau…md:90`: "nếu người dùng không muốn" | P | Ưu tiên P |
| 10 | Locator: XPath | nguồn P: `docs/learning/00…md:47` (lời dặn 6): "không dùng XPath dài" | P `CLAUDE.md:72`, L R18: "Không dùng XPath, không `.nth()` cố định" | Quy tắc topic | Chặt hơn, đã dùng thật; lời dặn giữ nguyên văn vì là bộ đóng, ghi chú ở `rules-core.md` mục 2 |
| 11 | Hỏi trước commit | P `CLAUDE.md:112`, L R24: hỏi trước **mỗi** commit và push | L `yeu-cau…md:247`: commit theo nhóm, hỏi một lần | Gộp | Không trái nhau khi một lần hỏi liệt kê đủ mọi commit của nhóm (C-35) |
| 12 | Trạng thái sau review | P `CLAUDE.md:81`: chỉ ✅ khi mọi chỗ đã sửa; `qa-orchestrator.md:75`: lượt 2 "tới khi ✅" | L R16 `yeu-cau…md:70`, `:182`: sửa cái chặn việc và sai sự thật, còn lại backlog | Gộp | Ba trạng thái: đã sửa (✅), một phần (R11), backlog có người duyệt; backlog không tính là đã sửa (C-24) |
| 13 | Trùng nội dung P và L | P `CLAUDE.md:80-124` | L R24–R26, R29–R31 | P | Giữ câu P, thêm chi tiết chỉ L có (vd danh sách không commit của R26, máy kiểm của R31) |
| 14 | Bug bị bác ở HITL #3 | nguồn P: `docs/ai-agent-workflow.md:90`, `qa-orchestrator.md:151`: chuyển thành script-issue cho healer | nguồn L: `.claude/commands/qa-orchestrator.md:193`: "loại bỏ false positive" | Theo nguyên nhân | Code test sai → healer (P); expected sai → test-impl + duyệt lại TC (K quyết định 11); hành vi ngoài requirement → `q-and-a.md` (Khuyến nghị, F-06) |
| 15 | Ký hiệu mức phát hiện | nguồn P: `.claude/agents/qa-reviewer.md:214`, `:26`; `qa-orchestrator.md:73,84`: ký hiệu màu đỏ, cam, vàng và dấu hỏi; chữ Critical / Major / Minor | K quyết định 8 | K | Chữ: Nghiêm trọng, Lớn, Nhỏ, Nghi ngờ; "Đã kiểm chứng" thay ký hiệu cặp; severity của bug giữ nguyên |
| 16 | Ký hiệu báo tiến độ | P `CLAUDE.md:91-94`, L R30: biểu tượng trước 4 phần | nguồn P: `docs/ke-hoach-kiem-thu.md:218`: nhãn chữ; K quyết định 13 | K | Không emoji trang trí; giữ nguyên chữ của 4 phần (C-27) |
| 17 | Khi nào chạy lượt 2 | P `qa-orchestrator.md:75`: kiểm lại lượt 2 "tới khi ✅" | P `qa-orchestrator.md:84`: lượt 2 chỉ khi lượt 1 còn mức nghiêm trọng hoặc lớn | K quyết định 9 | Câu sau (chốt ở đồ án mẫu 2026-11-27) cụ thể hơn; viết thành luật lượt 2 ở `pipeline-principles-core.md` mục 4.2 |
| 18 | Phát hiện Lớn của review code test trước lần chạy chính thức | P `qa-orchestrator.md:74`: kết luận cần sửa đưa vào HITL kế tiếp (tức sau lần chạy chính thức) | K quyết định 10 | K | Luật trước lần chạy chính thức (`pipeline-principles-core.md` mục 4.3) |
| 19 | Định nghĩa xong: test bug đã biết | L `yeu-cau…md:254`: "Toàn bộ test chạy pass (bug đã biết dùng `test.fail()`)" | L R10 `yeu-cau…md:60`; nguồn P: `docs/ke-hoach-kiem-thu.md:152`: pass, hoặc fail kèm bug report đã duyệt | P | Câu P đúng với R10 (C-13; khung kế hoạch mục 7) |
| 20 | Quy tắc mới trong lúc làm đồ án | L `yeu-cau…md:259`: bổ sung ngay vào mục 3 của file yêu cầu | Bản gom `AGENTS.md` mục 5, 6: ghi vào đồ án, cuối đồ án mới đưa về kit | Kit | Không sửa kit khi đang làm đồ án (`lessons-learned-core.md` mục 3) |
| 21 | Flaky có chặn không | P `qa-orchestrator.md:40`: "flaky → ghi nhận, không chặn" | nguồn P: `docs/ke-hoach-kiem-thu.md:153`: không còn test chập chờn chưa rõ nguyên nhân mới xong | Gộp | Flaky không chặn bước kế, nhưng chặn điều kiện xong (soát QA F-12); cách xác nhận ở file topic |
| 22 | Phân loại bài học #12, #23 | Hướng dẫn PM: giữ như bản gom (core) | Hướng dẫn QA F-04: chuyển về topic | PM | Quyết định chủ kit 16: cấu trúc file theo PM; bài học của hai mục đúng với mọi công cụ, chi tiết Playwright là ví dụ |
| 23 | Nhóm thuật ngữ Git và CI | Hướng dẫn PM 3.5: ở core | Hướng dẫn QA 2.9: ở topic | PM | Quyết định chủ kit 16 |
| 24 | Định nghĩa Bug / Defect | nguồn P: `docs/thuat-ngu.md:49`: "Hệ thống hoạt động khác với yêu cầu" | O ISTQB CTFL v4.0.1 mục 1.2.3: defect nằm trong sản phẩm công việc (code, tài liệu, script test); failure là biểu hiện khi chạy | O (sửa sự thật) | Câu P là nghĩa của failure (soát QA F-34); câu P giữ trong cùng ô làm nghĩa của failure |
| 25 | Thư mục gốc repo L | Hướng dẫn PM-11: chỉ lấy ý, viết lại (như tài liệu chưa rõ giấy phép) | K quyết định 3 | K | Repo L thuộc chủ kit, được dùng toàn bộ và trích nguyên văn |
| 26 | Tên model | L `CLAUDE.md:64-72`: ghi số phiên bản model | P `qa-orchestrator.md:85`: "model Sonnet" | Bí danh | Tên model đổi theo thời gian; dùng `sonnet` / `opus`, không ghi vào frontmatter (`pipeline-principles-core.md` mục 1.2) |
| 27 | Mốc hoàn tất khi Resume | P `qa-orchestrator.md:188`, L `qa-orchestrator.md:262`: có `rtm-report.html` → hoàn tất | P `qa-orchestrator.md:45`: sau RTM còn review defects, review cuối, người duyệt commit | Khuyến nghị | Mốc hoàn tất sau review cuối và cổng commit (soát QA F-08) |
| 28 | Tái hiện bug trước hay sau HITL #3 | L `yeu-cau…md:168`: tái hiện bằng tay trong bước executor | nguồn P: `docs/ai-agent-workflow.md` mục 3, 5 (luật 4): bug-reporter tái hiện độc lập sau HITL #3 | P | Áp ở file topic |
| 29 | Lệnh chạy chính thức | L `yeu-cau…md:162-163`: không cờ, `--repeat-each=2` | P `CLAUDE.md:19,24`: `--official`, `test:stability` | P | Lệnh của L bị script từ chối; áp ở file topic |
| 30 | Số cột `test-cases.csv` | L `yeu-cau…md:144`: 15 cột | nguồn P: `.claude/agents/test-impl.md:32`: 16 cột có `screen` | P | RTM đọc cột `screen`; khuôn chốt một nơi ở `tooling-web-api-playwright.md` mục 5, agent test-design, test-impl chép trùng từng chữ (quyết định chủ kit 15; soát QA F-02) |
| 31 | Chuẩn bị code trong lúc chờ HITL | L `yeu-cau…md:245`: chuẩn bị Page Object trong lúc chờ | P `qa-orchestrator.md`: viết code chỉ sau HITL #2 | Gộp | Được chuẩn bị phần không phụ thuộc câu trả lời, chỉ ở thư mục nháp (`pipeline-principles-core.md` mục 6) |
| 32 | Trích dẫn bằng chứng | nguồn P: `.claude/agents/qa-reviewer.md:22,193`: `file:dòng` | ADD-02: mốc bền, không số dòng trơn | P + ADD-02 | Giữ `file:dòng`, thêm phiên bản soát và mốc bền (Khuyến nghị; ADD-02 bản QA sửa) |
| 33 | Đề xuất bổ sung nhận vào | Hướng dẫn PM mục 7: giữ 18 | Hướng dẫn QA mục 7: nhận hoặc sửa khoảng 39 | QA | Quyết định chủ kit 6; mục chưa kiểm chứng hiệu lực Khuyến nghị |
| 34 | Giữ ký hiệu mức ở v0.1 | Hướng dẫn PM mục 2.7: giữ tới v0.2 | K quyết định 8 | K | Đổi sang chữ ngay ở v0.1 |
| 35 | Bản HTML của sơ đồ | P `CLAUDE.md:106`: cập nhật md + HTML cùng commit | K quyết định 12 | K | Bỏ HTML; Mermaid trong md là nguồn chuẩn duy nhất (C-31) |
| 36 | Tên topic | Bản gom: `e2e-api-playwright` | Quyết định chủ kit (2026-12-12): `web-api-playwright` theo quy ước `<đối tượng>-<công cụ>` | K | Đặt tên topic theo đối tượng test và công cụ; các topic dự kiến đặt cùng quy ước |

## 4. Nội dung không đưa vào

| Mục nguồn | Lý do |
|---|---|
| nguồn P: `docs/learning/01`–`11` phần dạy cho người mới (làm mẫu, giải thích từng bước) | Kit không dạy; phần "Lỗi hay gặp", "Checklist", "Ngoài thực tế" đi vào `guide-automation-web-api-playwright.md` (cụm topic) |
| nguồn P: `docs/learning/00` bảng "Cách học trong dự án này" (khung có biểu tượng) | Khung giữ ở C-34 bằng chữ, bỏ biểu tượng trang trí |
| nguồn P: `docs/tong-quan-du-an.md` (hồ sơ đồ án học) | Riêng đồ án mẫu; số liệu chính giữ làm bằng chứng ở `sources-core.md` mục 1 và ví dụ của template |
| nguồn P: `docs/test-summary-report.md`, `docs/ke-hoach-kiem-thu.md` số liệu, tên người | Chỉ giữ làm "Ví dụ (đồ án mẫu)"; khung ở template |
| nguồn P: `docs/ai-agent-workflow.html`, bản HTML của sơ đồ trong bản gom | Quyết định chủ kit 12; còn ở commit mốc `ccf6531` và repo P |
| P `CLAUDE.md` dòng đầu "Đọc trước" (link `tong-quan-du-an.md`, `ai-agent-workflow.md`) | Thay bằng thứ tự đọc ở khung `CLAUDE.md` (`kickoff-checklist-core.md` mục 4) |
| L `QC-Agent-Teams.html` | Bản đồ quan hệ agent đã nằm trong bảng vai của pipeline topic; HTML không phải nguồn chuẩn |
| L `login-form-test/`, `auto-scripts/` | Dữ liệu và code của bài tập học, không phải quy tắc |
| L `CLAUDE.md` "Cấu trúc file trong một QA run" (`qa/q-and-a.md`, `internal-question.md`) | Trái cấu trúc của P (sổ xung đột dòng 3, 7) |
| A các ví dụ MiniShop, Wallet ABC và số liệu đi kèm | Số minh họa, không có nguồn đo |
| A bộ chỉ số D/N, A/N, V/N, VA/A | Không lấy nguyên dạng; phần đáng lấy (mẫu số 0, tách pass lần đầu và flaky, phần chưa kiểm lên đầu) ở C-15 và template báo cáo hoàn tất |
| A mẫu Go / No-Go, ROI automation, post-mortem | Ngoài phạm vi topic, chưa dùng thật |
| Đề xuất hoãn hoặc bác (ADD-09 và các mục khác theo soát QA, AGT-02) | Ghi ở `BACKLOG.md` của repo kit (chỉ ở kit); trạng thái ở mục 7.2 |
| nguồn P: `docs/learning/02`–`11` các mục checklist tự học của người học | Kit không dạy; checklist dùng cho việc test đã vào `guide-automation-web-api-playwright.md` §9 |

## 5. Giấy phép và cách dùng

- **P, L**: repo của chủ kit; trích nguyên văn, ghi commit ở mục 1.
- **Tài liệu ngoài không có giấy phép rõ ràng**: chỉ lấy ý, viết lại hoàn toàn bằng lời của kit, không trích dẫn, không ghi tên tác giả hay repo; không chép câu, bảng, số minh họa; phần viết lại là ý của kit (K), hiệu lực Khuyến nghị.
- **O, ISTQB và ISO**: giữ bản quyền; chỉ dẫn mục, diễn giải ngắn, không chép bảng hay đoạn syllabus.
- **O, Playwright, OWASP, GitHub Docs**: dẫn URL, diễn giải; đoạn trích ngắn đặt trong ngoặc kép kèm nguồn.
- Kit không chứa đường dẫn máy, tên người dùng máy, email ngoài email noreply của GitHub; số liệu và tên hệ thống của đồ án mẫu là hệ thống demo công khai.

## 6. Quyết định chủ kit

Kit trích bằng "quyết định chủ kit n" (hoặc "K quyết định n"); quyết định thắng hướng dẫn hợp nhất của PM và QA.

- **1 → 23**: chốt ngày 2026-12-11 → 2026-12-13 cho đợt hợp nhất v0.1; bản đầy đủ `reviews/decisions-v0.1.md` (chỉ ở kit, không copy sang đồ án).
- **24 → 29**: chốt ngày 2026-12-13 cho đợt v0.2, chủ kit uỷ quyền project-manager quyết; **30 → 32**: chủ kit chốt ngày 2026-12-14 theo đề xuất tiếp nhận của project-manager; bản đầy đủ `reviews/decisions-v0.2.md`; việc sửa kit theo các quyết định này do cụm 8-0 làm.
- **33, 34**: chủ kit chốt ngày 2026-12-18 ở vòng sửa sau soát bài học đồ án W (RW-10, RW-11); bảng dưới là bản đầy đủ, việc sửa ghi ở bảng "Xử lý sau review" của `reviews/review-kit-v0.2-lessons-w.md` (chỉ ở kit).
- **35, 36**: chủ kit chốt ngày 2026-12-22 khi đóng đồ án bảo mật, trước topic performance; bảng dưới là bản đầy đủ.
- **37 → 39**: chủ kit chốt ngày 2026-12-23 cho topic performance, theo ý kiến của project-manager về kế hoạch cụm 8b; bảng dưới là bản đầy đủ.
- **40 → 42**: chủ kit duyệt ngày 2026-12-23 cho topic database-sql, theo đề xuất của project-manager ở kế hoạch cụm 8c; bảng dưới là bản đầy đủ.

| # | Nội dung | Tác động lên kit | File chịu ảnh hưởng |
|---|---|---|---|
| 1 | Không tự viết lại: hợp nhất các nguồn hài hòa, đủ ý; khi phân vân thì giữ nội dung thay vì cắt, để không mất câu chữ đã chạy thật; không lặp ý | Câu P, L giữ nguyên văn; không cắt thân bài agent để đạt ngân sách độ dài | Mọi file; máy kiểm của kit K11, K13 (chỉ ở kit) |
| 2 | Thứ tự ưu tiên khi trùng hoặc trái nhau: P → L → O; câu chữ P giữ nguyên văn tối đa | Sổ xung đột ở mục 3; chọn bên theo thứ tự này | `sources-core.md` mục 3; mọi file quy tắc |
| 3 | Repo L được lấy hết, kể cả thư mục gốc, trích nguyên văn | L là nguồn nguyên văn như P (sổ xung đột dòng 25) | `sources-core.md` mục 1, 2.5 |
| 4 | Tài liệu ngoài không có giấy phép rõ ràng: chỉ lấy ý, viết lại bằng lời của kit | Phần viết lại là ý của kit, hiệu lực Khuyến nghị; không trích dẫn, không chép câu, bảng, số | `sources-core.md` mục 5; dòng **Nguồn** của mọi khối |
| 5 | Hệ mã `C-`, `PW-`, `LC-`, `LPW-`, `CK-<bước>`; mã gốc ghi ở dòng **Nguồn**; không đổi, không dùng lại số | Mọi quy tắc, bài học, mục checklist có mã | `rules-*`, `lessons-learned-*`, `kickoff-checklist-core.md`, agent qa-reviewer |
| 6 | Đề xuất bổ sung theo kết luận QA (Nhận, Sửa); mục chưa kiểm chứng là Khuyến nghị; mục hoãn, bác vào BACKLOG | ADD, TPL, AGT nhận vào kit với hiệu lực Khuyến nghị (mục 2.6, 7) | `sources-core.md` mục 2.6; BACKLOG của kit |
| 7 | Agent gắn công cụ đổi tên ngay: `script-gen-playwright`, `executor-playwright`, `healer-playwright`; agent không gắn công cụ giữ tên | Tên file, `name:`, mọi chỗ gọi tên; thân bài giữ nguyên văn P | 3 agent `*-playwright`, pipeline, orchestrator; check-kit K18 |
| 8 | Mức phát hiện viết bằng chữ: Nghiêm trọng, Lớn, Nhỏ, Nghi ngờ; severity của bug giữ Critical / High / Medium / Low | Thay ký hiệu màu trong review, orchestrator, agent | `pipeline-principles-core.md` mục 4.2; agent qa-reviewer; check-kit K15 |
| 9 | Lượt review 2 chỉ chạy khi lượt 1 còn Nghiêm trọng hoặc Lớn; còn lại orchestrator tự kiểm | Luật lượt 2 | `pipeline-principles-core.md` mục 4.2; orchestrator; pipeline mục 6.2 |
| 10 | Luật trước lần chạy chính thức sau review script-gen (nguyên văn; Nghi ngờ liên quan oracle, `test.fail()`, số test coi như Lớn) | Cổng không có HITL giữa bước 3 và bước 4 | `pipeline-principles-core.md` mục 4.3; pipeline mục 5.2; orchestrator |
| 11 | Bug bị bác ở HITL #3 vì expected sai: test-impl sửa expected → HITL #2 thu nhỏ → script-gen-playwright sửa code → chạy lại; healer không sửa expected | Đường bác thứ hai của HITL #3 | `pipeline-principles-core.md` mục 3.1; pipeline mục 5.3; orchestrator; agent test-impl, script-gen-playwright, healer-playwright |
| 12 | Bỏ file sơ đồ HTML ở v0.1; Mermaid trong md là nguồn chuẩn duy nhất | Không có bản HTML; sinh HTML bằng script để BACKLOG | Mọi sơ đồ; C-31; BACKLOG của kit |
| 13 | Không emoji trang trí; mức phát hiện viết bằng chữ | Ký hiệu có chức năng (✅ ❌ ⚠️) được giữ | Mọi file; check-kit K3 |
| 14 | v0.1 giữ 7 agent; project-manager, approval-advisor hoãn | Không thêm agent ở v0.1 | `agents/`; BACKLOG của kit |
| 15 | Mẫu file theo danh sách PM (kế hoạch test, báo cáo hoàn tất, requirement); khuôn `q-and-a.md`, `defects.md`, `triage.md` giữ trong agent; khuôn mâu thuẫn chốt một nơi | Khuôn CSV chốt một nơi ở `tooling-web-api-playwright.md` mục 5 (sổ xung đột dòng 30) | 3 file `template-*`; agent test-design, executor-playwright, bug-reporter; tooling mục 5 |
| 16 | PM và QA khác nhau: cấu trúc, quản trị, mã, sơ đồ theo PM; quy trình kiểm thử, checklist, phát hiện theo QA; quyết định chủ kit thắng cả hai | Cách chọn bên ở sổ xung đột dòng 22, 23, 33 | `sources-core.md` mục 3 |
| 17 | Vòng đời kit: "template có trước → làm đồ án thật → rút kinh nghiệm, sửa template"; không gắn nhãn nháp cho topic | Hiệu lực từng quy tắc vẫn theo nguồn | `README.md` của kit; `doc-standard-core.md` mục 8 |
| 18 | Tên topic theo `<đối tượng>-<công cụ>`: `web-api-playwright` và 5 topic dự kiến | Đổi tên topic, file `*-web-api-playwright.md` | `topics/`; check-kit K18 |
| 19 | Nguồn của 5 topic mới theo thứ tự: topic `web-api-playwright` đã soát xong → đồ án của chủ kit → tài liệu tham khảo cùng chủ đề (chỉ lấy ý, viết lại) → nguồn uy tín | Topic mới lấy topic này làm khuôn | BACKLOG của kit (topic v0.2) |
| 20 | PM, QA hướng dẫn trước khi viết và soát sau khi viết; viết rõ, chia mục, dùng Mermaid khi giúp trực quan | Mọi topic mới qua hướng dẫn và soát | `reviews/` của kit; BACKLOG của kit |
| 21 | Agent của topic mới vào kho chung; agent gắn công cụ mang hậu tố công cụ; agent của đồ án chatbot xét theo hướng dẫn PM, QA | Thay quyết định 14 về agent của topic mới | `agents/`; `AGENTS.md` mục 5 |
| 22 | Mỗi thư mục của kit có README (mục tiêu, bảng file, liên hệ, sơ đồ); README copy sang đồ án đổi tên `readme-*.md`; `docs/qa-kit/README.md` là bản đồ sinh lúc mở đồ án | README thư mục, bảng copy, khung bản đồ | README thư mục; `kickoff-checklist-core.md` mục 2; `template-qa-kit-map-core.md`; check-kit K16, K17 |
| 23 | Soát một phiên bản kit tối đa 2 lượt (lượt 1 toàn bộ, lượt 2 chỉ phần đã sửa); còn Lớn sau lượt 2 thì sửa đúng chỗ và tự kiểm bằng dữ liệu mẫu, không mở lượt mới; phần còn lại vào BACKLOG kèm lý do. Topic mới: 1 lượt soát PM + QA, 1 lần chạy thử kickoff, 1 vòng sửa | Giới hạn số lượt soát kit | `CLAUDE.md` mục "Khi sửa chính kit"; `BACKLOG.md` (chỉ ở kit) |
| 24 | Cụm nền 8-0 làm trước 5 topic v0.2: tách phần Playwright khỏi agent chung, ghép công cụ topic lúc copy, mỗi topic một lệnh điều phối mỏng, `security-web-api` dùng topic nền `web-api-playwright`; cộng 12 đề xuất core của hướng dẫn QA v0.2 | 8-0 giữ mọi file chung; cụm topic không sửa file chung | core; 4 agent chung; `commands/`; `AGENTS.md`; `tools/check-kit.mjs`; BACKLOG của kit |
| 25 | Quy tắc từ đồ án chatbot (nguồn B, chưa đóng): Bắt buộc khi dòng **Nguồn** trỏ được hồ sơ cổng của B, còn lại Khuyến nghị; không thêm nhãn thứ ba. Ba luật an toàn Bắt buộc ngay: RoE trước mọi request bảo mật; payload chính thức, lành tính; chỉ hệ thống được phép | Mã nguồn `B`; nâng mức khi B đóng đợt, ghi CHANGELOG | `sources-core.md` mục 1; `doc-standard-core.md` mục 8; `rules-core.md` |
| 26 | Agent lấy từ đồ án chatbot: nhận `project-manager` (chung), `red-teamer-llm`, `script-gen-llm`, `executor-llm`; hoãn `approval-advisor`; không nhận `product-owner`, `bot-dev` ở v0.2; red-teamer cho web vào BACKLOG | Security lập kế hoạch tấn công bằng test-design, test-impl, executor-zap, duyệt ở HITL #2 | `agents/`; BACKLOG của kit (BL-10, BL-11) |
| 27 | Stack v0.2: Juice Shop + Playwright + ZAP; k6 v2 + QuickPizza (hoặc Juice Shop); PostgreSQL + pytest + Chinook (thêm Pagila nếu giấy phép ổn); chỉ Android, Appium 4 + WebdriverIO + TypeScript, chạy chính thức trên emulator; chatbot: runner Python của B. Chi tiết: `reviews/decisions-v0.2.md` | Đích mặc định `127.0.0.1`; ảnh Docker ghim digest; tên thiết bị thật chỉ ở setup-env của đồ án | `tooling-<topic>.md`, `setup-env-<topic>.md` của 5 topic |
| 28 | Phiên bản: một tag `kit-v0.2.0` khi đủ 5 topic; mỗi topic xong có tag chú thích `kit-v0.2.0-<topic>`; "một đợt topic tăng số phụ" | Chủ kit duyệt từng tag | `AGENTS.md` mục 5; `CHANGELOG.md` (chỉ ở kit) |
| 29 | Giáo trình ISTQB đọc bằng `pypdf` như đợt v0.1, không cài thêm; cần cài thì hỏi chủ kit (C-44) | Mỗi cụm đọc giáo trình của topic mình, ghi số mục và ngày đọc rồi bỏ nhãn Nghi ngờ | `sources-core.md` mục 4 của từng topic |
| 30 | Cổng HITL #0 "Tiếp nhận và cho phép" ở core cho mọi topic, luôn trước request đầu tiên tới hệ thống được test; agent `intake` chung cho mọi topic đọc tài liệu và yêu cầu, ghi `intake.md` | RoE của security, cho phép tải của performance là mục của phiếu này, không thêm cổng riêng | `pipeline-principles-core.md`; `agents/intake.md`; `kickoff-checklist-core.md` |
| 31 | Lần chạy thật trong điều kiện xong của 8-0 chỉ tới HITL #1 (tiếp nhận, bước 0, thiết kế test); chạy trọn tới báo cáo bug để ở lần chạy thử của topic security | Giảm token của 8-0 | Biên bản chạy thử của 8-0 |
| 32 | Nguồn spec: AI hỏi người dùng spec ở đâu, định dạng hay hệ thống nào; tùy nguồn, AI đề xuất cài MCP liên quan hoặc cách khác để đọc được toàn bộ spec; cài thêm vẫn phải được người dùng đồng ý (C-44) | Không đòi người dùng tự export; không tự cài | `agents/intake.md`; `template-intake-core.md` |
| 33 | Mã mới đặt ở mục hợp chủ đề; "không chèn" chỉ nói về số: không chen số vào giữa dải đã cấp, không đánh lại số, không dùng lại số | Luật số ghi một nơi, các file khác trỏ về | `doc-standard-core.md` mục 9; `CLAUDE.md` (chỉ ở kit); `rules-core.md`, `rules-<topic>.md` mục 1; `lessons-learned-core.md` mục 3.3 |
| 34 | Phiên bản ghi một bài học là thứ yếu; phải giữ: AI ở mọi đồ án sau đọc được mọi bài học áp dụng (copy vào mọi đồ án, có trong thứ tự đọc; topic dựng trên topic nền đọc cả bài học, quy tắc của topic nền; ý không riêng công cụ ở file core). Bài học đồ án W ghi ở v0.2.0 | Thứ tự đọc nêu topic nền; ý chung của bài học W có chỗ ở core; máy kiểm K17 | Khung `CLAUDE.md` của đồ án (`kickoff-checklist-core.md` mục 4); `rules-core.md` mục 1; `pipeline-principles-core.md` mục 6; `CHANGELOG.md` (chỉ ở kit) |
| 35 | Đồ án đã xong không chạy lại chính thức; được thêm tài liệu, sơ đồ, cách trình bày, CI chạy lệnh có sẵn và sửa nhỏ cho đồ án dễ dùng hơn, ghi ở lịch sử thay đổi của file | Bài học mới của kit áp cho đồ án sau, không đo lại trên đồ án cũ | BACKLOG (BL-35 Bác); bảng lịch sử thay đổi của đồ án |
| 36 | Topic mới giảm trước điểm yếu dự kiến: feature rủi ro cao nhất, bảng phủ và mục "Cải tiến trong tương lai"; máy kiểm, ngưỡng tự động bù số lượt soát ít; ngưỡng từ nguồn có thật, vượt ngưỡng ghi thành bug, "đạt" phải có bằng chứng; topic performance thử công cụ mới trước; nêu giới hạn môi trường | Bù độ mỏng của đồ án một feature, một lượt soát; chi tiết theo topic ở hướng dẫn của topic | Pipeline, checklist của từng topic mới; [template-test-completion-report-core.md](template-test-completion-report-core.md) mục 9 |
| 37 | Feature của đồ án performance đầu tiên: luồng gợi ý pizza `POST /api/pizza` của QuickPizza (ghi cơ sở dữ liệu, có token, hành trình chính), kèm tải nền đọc không chấm điểm; chấm sao và hành trình đầy đủ ghi "chưa phủ" | Feature rủi ro cao nhất theo quyết định 36; ca đối chứng dùng cơ chế làm chậm, làm lỗi có sẵn của hệ thống | `setup-env-performance-k6.md`; pipeline của topic |
| 38 | Không có kịch bản chạy trên bản công khai của hệ thống mẫu ở v0.2; ý này vào BACKLOG | Luật đích của topic tải giữ một nghĩa, không ngoại lệ "được phép một chút" | PF-02; `BACKLOG.md` (chỉ ở kit) |
| 39 | Topic performance tự đủ, không có topic nền; phần chung nhỏ của code mẫu web chép lại, mỗi file chép ghi nguồn ở đầu file; tách thành thư viện chung khi topic thứ ba cần | Không kéo Playwright vào đồ án tải; code chép có nguồn để sửa hai bên | `pipeline-performance-k6.md`, `tooling-performance-k6.md`; `BACKLOG.md` (chỉ ở kit) |
| 40 | Feature của đồ án CSDL đầu tiên: luồng thuê và thanh toán của Pagila (`rental`, `payment`) kèm một migration mở rộng / thu hẹp; Chinook chỉ dùng trong test mẫu của code mẫu | Feature rủi ro cao nhất theo quyết định 36; Chinook không thành feature của đồ án | `pipeline-database-sql.md` mục 7; `README.md` của topic |
| 41 | Topic database-sql tự đủ, không có topic nền; quy tắc cần dùng của topic web viết lại trong `rules-database-sql.md` | Không kéo Playwright, `PW-nn` hay code mẫu web vào đồ án CSDL | `pipeline-database-sql.md`, `tooling-database-sql.md`, `README.md` của topic |
| 42 | CI của đồ án CSDL chạy test thật trên service PostgreSQL của GitHub Actions, ảnh ghim digest | CI nạp bản chụp, chạy test đơn vị có gác CSDL và lần nháp; lần chính thức vẫn chạy ở máy sau HITL #2 | `starter/.github/workflows/checks.yml`; `tooling-database-sql.md` mục 3 |

## 7. Mã soát và đề xuất

Mã phát hiện và đề xuất được trích trong kit. Trạng thái: **nhận** (đã vào kit, nơi ở ghi ở mục 2.6 hoặc ở `CHANGELOG.md`), **hoãn** (mục `BL-nn` của BACKLOG, chỉ ở kit), **bác**. Biên bản gốc nằm ở `reviews/` của kit (chỉ ở kit).

| Họ | Ở đâu | Nghĩa |
|---|---|---|
| `F-nn` | Hướng dẫn hợp nhất v0.1 của QA mục 6 | Phát hiện trên bản gom |
| `D-n` | Hướng dẫn QA mục 4.2 | Lệch giữa sơ đồ và chữ trên bản gom |
| `PM-n` | Hướng dẫn hợp nhất v0.1 của PM mục 0 | Phát hiện cấp dự án trên bản gom |
| `ADD-nn`, `AGT-nn`, `TPL-nn` | Danh sách 41 đề xuất bổ sung của đợt hợp nhất | Quy tắc, agent, mẫu file đề xuất thêm |
| `SQ-<nhóm>nn` | Soát QA v0.1 (`reviews/review-kit-v0.1-qa.md`, mã gốc `A-01` → `E-06`) | Phát hiện quy trình kiểm thử trên `96feb05` |
| `SP-nn` | Soát PM v0.1 (`reviews/review-kit-v0.1-pm.md`, phát hiện 1 → 19; lượt 2 `reviews/review-kit-v0.1-pm-r2.md`, phát hiện 20 → 26) | Phát hiện cấp dự án trên `96feb05` (lượt 2: `fa0adb6`) |
| `ST-nn` | Thử copy và 10 câu kiểm hiểu v0.1 (`reviews/trial-kickoff-v0.1.md`, ST-01 → ST-20; lượt 2 `reviews/trial-kickoff-v0.1-r2.md`, ST-21 → ST-34) | Chỗ khó hiểu, trái nhau, tham chiếu treo trên bản copy |
| `R2-nn` | Soát QA v0.1 lượt 2 (`reviews/review-kit-v0.1-qa-r2.md`) | Phát hiện mới của qa-reviewer trên bản sửa `fa0adb6` |
| `PM-20261213-n` | Hướng dẫn v0.2 của PM mục 0 (`reviews/guide-v0.2-pm.md`) | Phát hiện trên kit v0.1 ảnh hưởng tới v0.2 |
| `K-nn` | Hướng dẫn v0.2 của QA mục 9 (`reviews/guide-v0.2-qa.md`) | Đề xuất sửa core cho 5 topic v0.2 (khác "K" là mã nguồn quyết định chủ kit) |
| `G-nn` | Bản gộp hướng dẫn v0.2 mục 2 (`reviews/guide-merge-v0.2.md`) | Điểm PM và QA nói khác, đã chốt |

### 7.1 Hướng dẫn hợp nhất v0.1 (bản gom)

| Mã | Nội dung | Trạng thái |
|---|---|---|
| F-02 | Ba khung `test-cases.csv` khác nhau; RTM đọc cột `screen` | nhận: một khuôn ở `tooling-web-api-playwright.md` mục 5 |
| F-04 | Core chứa chi tiết Playwright và đồ án cũ | nhận: chi tiết công cụ chỉ còn dạng ví dụ |
| F-06 | Bug bị bác ở HITL #3 chỉ có đường về healer, healer không được sửa expected | nhận: bác theo nguyên nhân (quyết định chủ kit 11) |
| F-07 | Đầu ra của healer không qua review | nhận: `review-healer.md` sau mỗi vòng (Khuyến nghị) |
| F-08 | Chạy tiếp coi "có `rtm-report.html`" là hoàn tất | nhận: mốc hoàn tất sau cổng commit |
| F-12 | Flaky "không chặn" trái tiêu chí ra; xác nhận bằng một lần chạy lại | nhận: chặn điều kiện xong; thẻ "Chốt flaky" (SQ-E01) |
| F-16 | Trùng lặp lớn giữa core, pipeline, orchestrator | nhận một phần: bảng chạy tiếp chép hai nơi kèm luật sửa cùng commit; thứ tự hiệu lực ở `rules-core.md` mục 1 |
| F-18 | Vòng review không có giới hạn và lối thoát | nhận: làm lại tối đa 1 lần, sau đó dừng và báo người dùng |
| F-19 | Orchestrator sửa viewpoint, known-issues sau HITL #1 mà không ai soát | nhận: mục "Thay đổi sau HITL #1" của review test-impl |
| F-22 | Checklist executor thiếu đối chiếu số test và lần chạy khớp code | nhận: CK-EXEC-06, CK-EXEC-07 |
| F-26 | Ba cách đo ổn định khác nhau | nhận: một cách ở PW-21 |
| F-33 | `hitl_pending = "HITL #1"` đặt xa bước 1 | nhận |
| F-34 | Glossary định nghĩa bug bằng nghĩa của failure | nhận: theo CTFL v4.0.1 mục 1.2.3 |
| F-35 | Hoạt động test thiếu giám sát và điều khiển | nhận |
| F-41 | Báo tiến độ thiếu trở ngại và rủi ro mới | nhận: C-28 (Khuyến nghị) |
| F-42 | Nâng Playwright thì đối chiếu lại công cụ MCP của agent | nhận: `tooling-web-api-playwright.md` mục 8 |
| D-1 → D-7 | Lệch sơ đồ: màu hai nghĩa, thiếu vòng làm lại, healer không qua review, HITL #3 bác về healer, link HTML, thiếu bước hoàn tất, thiếu khối cập nhật sau HITL #1 | nhận: sơ đồ vẽ lại ở pipeline mục 2 |
| PM-11 | Thư mục gốc repo L chưa rõ người viết, giấy phép | nhận: quyết định chủ kit 3 cho lấy hết repo L |
| PM-13 | README code mẫu trỏ bảng không có ở tooling | nhận: `tooling-web-api-playwright.md` mục 6 |

### 7.2 Đề xuất bổ sung (ADD, AGT, TPL)

| Mã | Nội dung | Trạng thái |
|---|---|---|
| ADD-01 | Nhãn nguồn cho expected, chặn TC phụ thuộc câu hỏi chưa chốt | hoãn (BL-01) |
| ADD-02 | Trích dẫn bằng mốc bền, không chỉ số dòng | nhận |
| ADD-03 | Mẫu số 0 ghi N/A, không tuyên bố điều chưa đo | nhận (C-15) |
| ADD-04 | Không chạy được thì ghi Not run, không suy ra đạt | nhận (C-08) |
| ADD-05 | Che dữ liệu nhạy cảm trước khi đưa log, trace ra ngoài | nhận (C-42) |
| ADD-06 | Đổi cấu hình dùng chung: chụp mốc, đặt hạn, khôi phục | nhận (C-45) |
| ADD-07 | Bước hoàn tất đợt test | nhận (bước `[9]`) |
| ADD-08 | Luồng rút gọn cho test xác nhận và hồi quy | nhận (pipeline mục 9) |
| ADD-09 | Đổi agent, prompt, model thì chạy lại trên bộ feature chuẩn | hoãn (BL-02) |
| ADD-10 | Tri thức về hành vi sản phẩm có ngày kiểm, cách kiểm lại | nhận (bản QA sửa) |
| ADD-11 | Danh sách giữ lại khi nén ngữ cảnh, bàn giao phiên | nhận |
| ADD-12 | Test chưa bao giờ đỏ qua nhiều lần đổi code là nghi xanh giả | nhận (CK-CLOSE-04) |
| ADD-13 | Dọn dữ liệu thất bại âm thầm | nhận, gộp vào ADD-21 (PW-34) |
| ADD-14 | Số TC AI sinh không phải năng suất | nhận (C-46) |
| ADD-15 | Đăng nhập một lần bằng setup project, file trạng thái không vào git | nhận (PW-28); phần `.gitignore` của code mẫu hoãn (BL-07) |
| ADD-16 | Cố định múi giờ, ngôn ngữ; đồng hồ giả | nhận (PW-29) |
| ADD-17 | Mock chỉ cho thứ mình không kiểm soát | nhận một phần (PW-30); tag `@mock` trong RTM hoãn (BL-04) |
| ADD-18 | Cách ly test chập chờn có điều kiện, có hạn | nhận (PW-31) |
| ADD-19 | Kiểm tiếp cận tự động có giới hạn rõ | nhận (PW-32) |
| ADD-20 | Thao tác ghi thành công kiểm bằng nguồn độc lập | nhận (PW-33) |
| ADD-21 | Dọn dữ liệu sau khi lưu evidence, dọn lỗi phải báo | nhận (PW-34) |
| ADD-22 | Chạy song song ở máy để lộ lỗi phụ thuộc dữ liệu | nhận (PW-35) |
| ADD-23 | An toàn workflow CI | nhận (PW-36) |
| ADD-24 | Lần chạy ghi phiên bản code; RTM báo khi lệch | nhận ở v0.1.0 sau soát (`code_hash` của code mẫu; C-05) |
| ADD-25 | Chọn bộ hồi quy có luật nâng lên chạy toàn bộ | nhận, sửa theo SQ-D01 (phân tích ảnh hưởng của bản sửa) |
| ADD-26 | Kiểm điều kiện vào trước lần chạy chính thức | nhận (Phase 0 của executor-playwright) |
| ADD-27 | Nhãn triage `env-issue`, `spec-gap` | nhận; RTM đọc nhãn qua `run-results/labels.json` |
| ADD-28 | Xác nhận flaky bằng chạy lặp và so trace | nhận (PW-21) |
| ADD-29 | Sửa xong script-issue thì soát assertion lân cận | nhận (healer-playwright) |
| ADD-30 | Đổi locator phải trỏ đúng phần tử cũ; phần tử biến mất là nghi bug | nhận (healer-playwright) |
| ADD-31 | Checklist API theo OWASP API Top 10 2023 | nhận API3, API5 (PW-37); API4, API6, API9 hoãn (BL-06) |
| ADD-32 | Gửi đồng thời và khóa idempotency | nhận (PW-38) |
| ADD-33 | Dấu hiệu "test xanh giả" khi soát code | nhận (CK-SG-13) |
| ADD-34 | Khám phá theo phiên có charter | nhận (test-design, CK-TD-10) |
| ADD-35 | Bug API kèm thông tin để dev tra log | nhận (bug-reporter) |
| AGT-01 | Agent soạn báo cáo hoàn tất | nhận một phần: không thêm agent, người lập khác người soát; agent hoãn (BL-12) |
| AGT-02 | Agent soát PR từ góc nhìn QA | bác (BL-09) |
| TPL-01 | Mẫu báo cáo hoàn tất | nhận (`template-test-completion-report-core.md`) |
| TPL-02 | Mẫu charter khám phá | nhận (khuôn trong agent test-design) |
| TPL-03 | Checklist soát workflow CI | nhận (CK-CI-01) |
| TPL-04 | Bảng test cách ly và tri thức có hạn dùng | hoãn (BL-08) |

### 7.3 Soát v0.1 (đợt sửa trước tag `kit-v0.1.0`)

Nơi sửa của từng mã: `reviews/response-kit-v0.1.md` (chỉ ở kit).

| Mã | Nội dung | Trạng thái |
|---|---|---|
| SQ-A01 | RTM lấy lần chạy mới nhất kể cả tập con `-g`; lỗi môi trường thành Failed | nhận |
| SQ-A02 | Bug đã biết không qua HITL #3 và bước 6 khi không có bug mới | nhận |
| SQ-A03 | Kết quả lần chạy evidence không được lưu, không ai so | nhận |
| SQ-A04 | Code test đổi sau HITL #3 không có lần chạy chính thức và soát | nhận |
| SQ-A05 | RTM coi bug `Fixed` là đã đóng | nhận |
| SQ-A06 | RTM không thấy nhãn flaky | nhận |
| SQ-B01 | Định nghĩa xong thiếu TC làm tay | nhận |
| SQ-B02 | Checklist chưa phủ kế hoạch test, test lại, test tay, Phase 0, code đánh dấu bug, sửa expected | nhận |
| SQ-B03 | Khuôn `triage.md` thiếu mục mà file khác bắt ghi | nhận |
| SQ-B04 | Khuôn `defects.md` thiếu ngày, người báo, bản build | nhận |
| SQ-B05 | Chưa có máy kiểm tên cột CSV | nhận |
| SQ-C01 | Ba bộ tiêu chí severity, priority | nhận: C-16 là nơi duy nhất |
| SQ-C02 | Việc giao vượt công cụ của agent | nhận |
| SQ-C03 | Xác nhận flaky ghi "1 lần" nhưng chạy 2 lần | nhận |
| SQ-C04 | PW-01 ghi máy kiểm nhưng luật lint ở mức cảnh báo | nhận |
| SQ-C05 | Quyền ghi của test-impl, orchestrator lệch việc giao | nhận |
| SQ-C06 | Tên file chạy lặp theo giờ máy | nhận |
| SQ-C07 | Định nghĩa xong trái luồng test lại với bug đã đóng | nhận |
| SQ-C08 | LC-04 còn mã L cũ | nhận |
| SQ-C09 | Tên OWASP API9 | nhận |
| SQ-D01 | Bộ hồi quy chọn theo diff của repo test | nhận |
| SQ-D02 | Tiêu chí flaky không tách lỗi chập chờn của sản phẩm | nhận |
| SQ-D03 | Lần chạy chính thức không có trace | nhận |
| SQ-D04 | Lint không chặn `test.fixme()` | nhận |
| SQ-D05 | CI retry che flaky | nhận |
| SQ-D06 | RTM so số test với mọi TC kể cả TC làm tay | nhận |
| SQ-E01 | Chốt flaky không có người làm, đường ra | nhận |
| SQ-E02 | Không có tiêu chí cho kết luận review | nhận |
| SQ-E03 | Đường quyết định 11 không qua máy kiểm, qa-reviewer | nhận |
| SQ-E04 | Bảng chạy tiếp thiếu trạng thái; mất file trạng thái nhảy qua HITL #1 | nhận |
| SQ-E05 | Duyệt một phần ở HITL #3 bỏ rơi TC còn lại | nhận |
| SQ-E06 | CK-REQ gắn Khuyến nghị dù là điều kiện vào Bắt buộc | nhận |
| SP-01 | Quyết định chủ kit, mã soát trích mà không định nghĩa | nhận (mục 6, 7) |
| SP-02 | Chưa có bằng chứng chạy thử copy và 10 câu kiểm hiểu | nhận |
| SP-03 | Cảnh báo của check-kit chưa có lý do | nhận |
| SP-04 | Bản đồ `docs/qa-kit/README.md` của đồ án mồ côi | nhận |
| SP-05 | Luật copy ở 3 nơi không có máy so | nhận |
| SP-06 | `reviews/README.md` lệch thực tế | nhận |
| SP-07 | Tiêu đề mục 2.6 sai phạm vi | nhận |
| SP-08 | LPW-15 trích quy tắc bằng tên file | nhận |
| SP-09 | Sơ đồ pipeline thiếu đường `spec-gap` | nhận |
| SP-10 | Thứ tự CK-KICKOFF-11, 12 mâu thuẫn | nhận |
| SP-11 | Nơi lưu review và báo cáo hoàn tất của đợt chưa định | nhận |
| SP-12 | Hai mở đầu vượt ngưỡng | nhận |
| SP-13 | `classDiagram` ngoài chuẩn sơ đồ | nhận |
| SP-14 | Dòng văn xuôi dài làm nhiễu máy kiểm tài liệu của đồ án | nhận |
| SP-15 | K11 đo cả khối đầu bắt buộc | nhận |
| SP-16 | K13 chuẩn hoá thiếu | nhận |
| SP-17 | Rủi ro v0.2: agent, lệnh điều phối, checklist gắn một topic | hoãn (BL-23) |
| SP-18 | Ví dụ kế hoạch test ghi tên tài khoản của chủ đồ án mẫu | nhận |
| SP-19 | Câu chữ nguồn ngoài 11 file K13 so chưa được kiểm | hoãn (BL-17) |
| ST-01 | Máy kiểm tài liệu của đồ án dừng khi chưa có `qa-runs/` | nhận |
| ST-02 | check-kit không có `--help`, không kiểm được bản copy thật | nhận |
| ST-03 | Sổ xung đột dòng 30 trỏ sai nơi chốt khuôn CSV | nhận |
| ST-04 | Hiệu lực việc chốt flaky trái nhau | nhận |
| ST-05 | Trỏ sai mục giới hạn healer; mục 5.2 thiếu câu "chưa kiểm" | nhận |
| ST-06 | Nguyên tắc trỏ "mục Resume" không có; bảng của orchestrator thiếu dòng `spec-gap` | nhận |
| ST-07 | Biến thể hay bug mới: hai nơi nói khác, không ghi ai quyết | nhận |
| ST-08 | Bảng copy không tự đủ: không liệt kê agent, không nói orchestrator là lệnh | nhận |
| ST-09 | README copy sang đồ án mô tả bằng thư mục kit; danh sách file đích sai | nhận |
| ST-10 | Chú thích script trỏ file của đồ án mẫu | nhận |
| ST-11 | "Điền khung" không nói bỏ phần ngoài khung | nhận |
| ST-12 | Chỉnh code mẫu lúc copy thay vì ở bước 0 | nhận |
| ST-13 | Bản đồ không có chỉ mục theo chủ đề, không nói file nào thắng khi lệch | nhận |
| ST-14 | Hai khuôn JSON của file trạng thái khác nhau | nhận |
| ST-15 | Ghi chú trước khi nén ngữ cảnh không nói ghi vào file nào | nhận |
| ST-16 | Người quyết HITL #2 ghi hai cách | nhận |
| ST-17 | Bác lần hai cùng TC: người dùng chọn gì | nhận |
| ST-18 | Bug không tái hiện được ở bước 6 không có đường xử lý | nhận |
| ST-19 | Hai nơi gắn nhãn `needs-manual-fix` | nhận |
| ST-20 | Flaky đi tiếp "Bước 7" hay "Bước 6/7" | nhận |

### 7.4 Soát v0.1 lượt 2 và lần thử copy lượt 2

| Mã | Nội dung | Trạng thái |
|---|---|---|
| R2-01 | Tài liệu hứa gộp tập con sau khi code test đổi, script lại chặn mọi lần chạy | nhận: `spec_hashes` theo file spec, `code_hash` cho code dùng chung; kết quả còn hiệu lực theo từng TC (tooling mục 4; pipeline bước 5, 6, 7, mục 9; C-05) |
| R2-02 | Dấu hiệu lỗi môi trường tự nhận che nhãn `real-bug` | nhận: nhãn của `labels.json` thắng; dấu hiệu chỉ áp cho TC chưa có nhãn, ghi "tự nhận" |
| R2-03 | Nhãn flaky mất khi tập con sau pass | nhận: nhãn giữ tới `flaky_closed` của bước "Chốt flaky" hay người duyệt |
| R2-04 | Kết quả làm tay chưa xác nhận tính là Passed | nhận: `needs_human_confirm`, `confirmed_by`; RTM ghi "Chờ xác nhận" |
| R2-05 | Sơ đồ 2.1, 2.2 thiếu đường ra của chốt flaky, chuỗi đánh dấu bug | nhận |
| R2-06 | Câu cũ ở orchestrator, pipeline bước 7, PW-21 | nhận |
| R2-07 | Thứ tự hiệu lực nói tooling không đặt luật, nhưng tooling chốt định dạng file | nhận: ngoại lệ một dòng ở `rules-core.md` mục 1 |
| R2-08 | Hai cổng của luồng test lại không có dòng chạy tiếp, không có giá trị `hitl_pending` | nhận: `"Test lại"`, hai dòng ở bảng chạy tiếp |
| R2-09 | Người ghi `labels.json` không nhất quán | nhận: tooling mục 4 "Ai ghi" |
| R2-10 | Lần chạy evidence không giữ trace | nhận: `run-evidence.mjs` dùng `--trace=retain-on-failure` |
| R2-11 | Tên file làm tay theo phút, không nói UTC | nhận: `manual-YYYYMMDD-HHMMSS.json` giờ UTC, có `run_id` |
| R2-12 | Trạng thái bug đọc bằng chuỗi con ("not fixed" khớp fixed), gõ sai không báo | nhận: danh sách 10 trạng thái, so cả ô; `check-docs` kiểm 7 báo lỗi |
| R2-13 | Khung kế hoạch, checklist khởi động không trỏ họ CK-PLAN | nhận |
| R2-14 | Ví dụ kế hoạch thiếu tiêu chí mới của khung | nhận: một ghi chú ở mục 7 của ví dụ |
| R2-15 | Lần chạy gốc gắn `env-issue` chỉ là cảnh báo | nhận: thành Lỗi, exit 1 |
| R3-01 | File tái hiện `tests/repro/` của bước 6 tính vào code dùng chung, bắt chạy lại full mỗi lần đánh dấu bug | nhận: `tests/repro/` ra khỏi cả hai phần băm (`NOT_RESULT_CODE`), tooling mục 4, pipeline bước 6 |
| R3-02 | Test `test.fail()` fail đúng mong đợi không có nhãn, bị mẫu lỗi môi trường đổi thành Blocked | nhận: RTM ghi "Failed (bug đã biết)" trước khi xét mẫu |
| R3-03 | Không có kiểm `tests/data/bugs.ts` chỉ chứa `BUG_TICKETS` | hoãn (BL-26) |
| R3-04 | `flaky_closed.at` sai định dạng bị bỏ qua không báo; cảnh báo `confirmed_by` thiếu ngày ghi sai lý do | hoãn (BL-26) |
| SP-20 | Luật file thua nói hai cách; C-31 trích sai | nhận: một câu ở `rules-core.md` mục 1, chép vào `AGENTS.md`, bản đồ, orchestrator, `lessons-learned-core.md` |
| SP-21 | K21 và máy kiểm của code mẫu không bắt link ra ngoài đồ án | nhận |
| SP-22 | Cờ `--source-p`, `--project` thiếu giá trị | nhận: báo lỗi, exit 2 |
| SP-23 | K11 so thân bài với cả file P; không có trần đã duyệt | nhận |
| SP-24 | Tên PW-21 và dòng Hiệu lực lệch số lần chạy lại | nhận |
| SP-25 | "Tra nhanh" thiếu hệ thống dùng chung, không tái hiện được, quy tắc mới giữa đồ án | nhận |
| SP-26 | `CHANGELOG.md` của kit (chỉ ở kit) thiếu ADD-24, câu DoD mục 4 | nhận |
| ST-21 | Khung bản đồ dặn thay "tên agent" mà không có ô giữ chỗ | nhận |
| ST-22 | "Thay mọi `<…>`" đụng `<br/>` của Mermaid | nhận |
| ST-23 | Bản đồ trỏ `CLAUDE.md`, `docs/ai-log.md` chưa có lúc copy | nhận |
| ST-24 | Code mẫu không có `.gitignore`, `.env.example` | nhận một phần: `.gitignore` có trong `starter/`; `.env.example` vẫn tự tạo ở bước 0 |
| ST-25 | `--help` ghi `--project` là "K21 only" mà in đủ K1 → K21 | nhận |
| ST-26 | "Copy nguyên" không nói gồm thư mục con, file ẩn | nhận |
| ST-27 | bug-reporter chỉ nhắc HITL #3 khi chốt số bug | nhận |
| ST-28 | Nguyên tắc pipeline mục 4.2 trích quyết định bằng ngày | nhận |
| ST-29 | Chữ "còn" của luật lượt 2 hiểu hai cách | nhận |
| ST-30 | Nguyên tắc pipeline mục 3.1 thiếu bước soát trước khi chạy lại | nhận |
| ST-31 | "Tra nhanh" thiếu hiệu lực, không tái hiện được, ai thêm `test.fail()`, việc sau cổng, bảng bác bug | nhận |
| ST-32 | Dòng nguồn trích đường dẫn của P, L trùng dạng đường dẫn đồ án | nhận: ghi "nguồn P:", "nguồn L:" trước đường dẫn |
| ST-33 | Nhãn "Khi trái nhau" (thứ tự ưu tiên nguồn) lẫn với thứ tự hiệu lực giữa file | nhận: nhãn "Ưu tiên nguồn" |
| ST-34 | Tooling chốt khuôn CSV mà luật nói tooling không đặt luật | nhận (cùng R2-07) |

### 7.5 Hướng dẫn v0.2 và đề xuất tiếp nhận (cụm 8-0)

| Mã | Nội dung | Trạng thái |
|---|---|---|
| PM-20261213-2 | Kit chưa có cổng "được phép test" và danh sách đích | nhận: HITL #0 ở core (quyết định chủ kit 30), C-47, CK-KICKOFF-19, 20 |
| PM-20261213-8 | Bảng nguồn thiếu tài liệu tham khảo dùng cho v0.2 | đã bỏ: kit không ghi tài liệu chưa rõ giấy phép (mục 5) |
| K-01 → K-12 | Đề xuất core của QA v0.2 | nhận (quyết định chủ kit 24); đích từng mã ở mục 2.6 |
| G-01 | Tiền tố mobile `MOB-` / `LMOB-` | nhận: `doc-standard-core.md` mục 9 |
| G-05 | Mô hình cổng: core giữ cổng chung, topic chỉ thêm; bảng cổng theo topic | nhận, sửa theo quyết định 30 (bốn cổng gồm HITL #0): `pipeline-principles-core.md` mục 3 |
| G-08 | Bài học chéo topic từ B vào core | nhận: LC-20 → LC-24 |
| G-12 | Khung bước `[0]` → `[9]`, bước phụ có hậu tố chữ, nhánh `[R1]` → `[R3]` | nhận: `pipeline-principles-core.md` mục 10 (thêm `[0a]`) |
| G-13 | Họ checklist theo topic, file `checklist-<topic>.md` | nhận: `doc-standard-core.md` mục 9 |
| Đề xuất tiếp nhận của PM | Bước `[0a]`, agent `intake`, HITL #0, `RN-nn`, luật tài liệu là dữ liệu (bản lưu `reviews/proposal-intake-v0.2-pm.md`) | nhận theo quyết định chủ kit 30 → 32; chạy thật chỉ tới HITL #1 (quyết định 31) |

## Nguồn

- Mục 1: commit đọc bằng `git log -1` ở từng repo lúc hợp nhất (2026-12-11); commit của B đọc bằng `git rev-parse --short HEAD` lúc trích (2026-12-14); commit của W đọc bằng `git log -1` lúc đưa bài học về kit (2026-12-18).
- Mục 2.11: bản tóm nguồn chính thức của cụm 8b (đọc 2026-12-23) và lần thử môi trường của topic `performance-k6`; mục 6 dòng 37 → 39: kế hoạch cụm 8b mục 9 và ý kiến của project-manager về kế hoạch đó (chỉ ở thư mục làm việc của chủ kit).
- Mục 2.13: bản tóm nguồn chính thức của cụm 8c (đọc 2026-12-23) và lần thử môi trường của topic `database-sql` (chỉ ở thư mục làm việc của chủ kit).
- Mục 2.8: danh sách bài học lúc đóng đồ án W (18 mục), `docs/ai-log.md` và biên bản review của đồ án W.
- Mục 2, 3: hướng dẫn hợp nhất v0.1 (PM mục 2.1, 2.3, 3.7; QA mục 2.4–2.8, 6, 7) và quyết định chủ kit 1–16; file:dòng đã đối chiếu lại trên nguồn ở commit ghi ở mục 1.
- Mục 4, 5: hướng dẫn PM mục 3.7; danh sách "đã xem nhưng không đề xuất" của đợt đề xuất bổ sung.
- Mục 6: danh sách quyết định của chủ kit cho đợt hợp nhất v0.1 (bản lưu `reviews/decisions-v0.1.md`, chỉ ở kit), tóm tắt một dòng mỗi quyết định.
- Mục 2.6 (bảng K), 7.5: hướng dẫn v0.2 của PM, QA, bản gộp và đề xuất tiếp nhận (bản lưu ở `reviews/`, chỉ ở kit); quyết định chủ kit 24 → 32.
- Mục 7.4: biên bản soát lượt 2 của QA, PM và lần thử copy lượt 2 (bản lưu ở `reviews/`, chỉ ở kit); cách xử lý ở `reviews/response-kit-v0.1.md` mục "Lượt 2".
- Mục 7: hướng dẫn hợp nhất v0.1 của QA mục 4.2, 6, 7 và của PM mục 0 (bản lưu `reviews/guide-merge-v0.1-qa.md`, `reviews/guide-merge-v0.1-pm.md`); danh sách đề xuất bổ sung (`reviews/additions-v0.1.md`); biên bản soát v0.1 và lần thử copy ở `reviews/` (chỉ ở kit).
