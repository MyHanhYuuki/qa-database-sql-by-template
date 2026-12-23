# Bản đồ tài liệu kit của đồ án

Bản đồ các file kit đã copy vào đồ án và quan hệ giữa agent, lệnh điều phối, tài liệu kit và kết quả chạy.

- **Phiên bản kit**: v0.2.0-dev+37c4203
- **Topic**: database-sql
- **Agent**: 8 trong `.claude/agents/`, lệnh `/qa-orchestrator` trong `.claude/commands/`
- **Thứ tự đọc**: `CLAUDE.md` của đồ án, mục "Đọc trước" (viết ở CK-KICKOFF-12, sau khi copy)
- **Khi file lệch nhau**: rules → pipeline → orchestrator → agent (mục "Thứ tự hiệu lực")

## Sơ đồ quan hệ

Sơ đồ cho thấy file nào gọi, đọc, ghi file nào trong đồ án. Hình khối: chữ nhật = lệnh điều phối, agent theo bước; bo tròn = qa-reviewer, máy kiểm; hình thoi = người duyệt; hình bình hành = file, thư mục.

```mermaid
flowchart LR
    subgraph CFG["Cấu hình AI"]
        CM[/"CLAUDE.md<br/>quy ước, thứ tự đọc"/]
        OR["/qa-orchestrator<br/>.claude/commands/"]
        AG[".claude/agents/<br/>agent theo bước"]
        QR(["qa-reviewer<br/>.claude/agents/"])
    end
    subgraph KIT["docs/qa-kit/"]
        KC[/"file core<br/>rules, pipeline-principles, lessons"/]
        KT[/"file topic<br/>pipeline, rules, tooling"/]
        RM[/"README.md (bản đồ)<br/>readme-*.md"/]
    end
    subgraph RUN["Kết quả chạy"]
        QF[/"qa-runs/feature/<br/>tài liệu, triage, defects, rtm"/]
        RV[/"qa-runs/feature/reviews/<br/>reviews/ cấp repo: hoàn tất, kế hoạch"/]
        TS[/"tests/, scripts/<br/>code test, máy kiểm"/]
        AL[/"docs/ai-log.md<br/>knowledge-base/"/]
    end
    US{"Người duyệt<br/>HITL, commit"}
    CM -- "trỏ tới" --> KC
    CM -- "trỏ tới" --> KT
    RM -. "giải thích" .-> KC
    RM -. "giải thích" .-> AG
    OR -- "gọi" --> AG
    OR -- "gọi" --> QR
    AG -- "đọc" --> KT
    AG -- "ghi" --> QF
    AG -- "ghi" --> TS
    QR -- "đọc" --> KC
    QR -- "ghi" --> RV
    OR -- "dừng ở cổng" --> US
    OR -- "ghi" --> AL

    classDef agent fill:#E1F5EE,stroke:#1D9E75,color:#1b1b1b
    classDef review fill:#E8E6FA,stroke:#6a5fc9,color:#1b1b1b
    classDef human fill:#FAEEDA,stroke:#BA7517,color:#1b1b1b
    classDef file fill:#FAECE7,stroke:#D85A30,color:#1b1b1b
    class OR,AG agent
    class QR review
    class US human
    class CM,KC,KT,RM,QF,RV,TS,AL file
```

Đọc sơ đồ:

- Agent không gọi nhau; chỉ `/qa-orchestrator` gọi agent và qa-reviewer, rồi dừng ở cổng của người.
- `docs/qa-kit/` chỉ đọc trong lúc làm đồ án; bài học mới ghi vào `docs/ai-log.md`, cuối đồ án mới đưa về kit.
- `readme-*.md` giải thích từng nhóm file; README của thư mục không nằm trong `.claude/`.

## Tra nhanh

Câu hỏi hay gặp và nơi trả lời (số mục theo topic database-sql).

| Cần tra | File, mục |
|---|---|
| Cổng của người: HITL #1, #2, #3, commit / push; duyệt một phần | `pipeline-database-sql.md` mục 5; vì sao có cổng: `pipeline-principles-core.md` mục 3 |
| Việc ngay sau mỗi cổng (vd sau HITL #2 là bước nào, agent nào) | thẻ bước kế tiếp ở `pipeline-database-sql.md` mục 4 |
| Bác bug ở HITL #3: theo nguyên nhân, ai sửa gì | `pipeline-database-sql.md` mục 5.3; `pipeline-principles-core.md` mục 3.1 |
| Hiệu lực Bắt buộc và Khuyến nghị: khác nhau thế nào, bỏ qua Khuyến nghị thì làm gì | `rules-core.md` mục 1 "Cách đọc" |
| Vòng lặp và giới hạn: làm lại, lượt 2, healer, góp ý HITL #2, bác lần hai | `pipeline-database-sql.md` mục 6.2; luật lượt 2 và tiêu chí kết luận review: `pipeline-principles-core.md` mục 4.2 |
| Luật trước lần chạy chính thức | `pipeline-principles-core.md` mục 4.3; `pipeline-database-sql.md` mục 5.2 |
| Ai chạy lần chính thức, chạy thử ghi ra đâu | `rules-database-sql.md` PW-20; `pipeline-principles-core.md` mục 6 |
| Đánh số bug, biến thể hay bug mới, ai quyết | `pipeline-database-sql.md` mục 7 ý 4 |
| Ai thêm `test.fail()`, đánh dấu bug sau HITL #3 | `pipeline-database-sql.md` mục 4 (thẻ "Bước 6"); `rules-database-sql.md` PW-17, PW-18 |
| Không tái hiện được một phát hiện review hay một bug | `rules-core.md` C-26; `pipeline-principles-core.md` mục 5; bug ở bước 6: `.claude/agents/bug-reporter.md` mục 1 |
| Hệ thống dùng chung: ngân sách request, hết ngân sách thì dừng | `pipeline-principles-core.md` mục 8; CK-KICKOFF-06 ở `kickoff-checklist-core.md` mục 1; kế hoạch test mục 5, 7 |
| Flaky: nhãn, chốt, đường ra | `rules-database-sql.md` PW-21; `pipeline-database-sql.md` mục 4 (thẻ "Chốt flaky"), mục 6.1 |
| Test lại và hồi quy sau khi bug được sửa | `pipeline-database-sql.md` mục 9 |
| Chạy tiếp sau khi phiên đứt | `pipeline-database-sql.md` mục 8.2; file trạng thái, mốc cổng, ghi chú phiên: `pipeline-principles-core.md` mục 7 |
| Khuôn CSV (`viewpoint.csv`, `test-cases.csv`), hợp đồng script, RTM chọn lần chạy | `tooling-database-sql.md` mục 4, 5 |
| Khuôn `triage.md`, `defects.md`, `q-and-a.md` | file agent trong `.claude/agents/` (executor, bug-reporter, test-design) |
| Severity, priority | `rules-core.md` C-16; bản của đồ án ở kế hoạch test mục 5.1 |
| Định nghĩa xong của feature | `pipeline-database-sql.md` mục 11 |
| Quy tắc, bài học mới nảy ra giữa đồ án; hai file kit nói khác nhau | `lessons-learned-core.md` mục 3.1; mục "Thứ tự hiệu lực" dưới |
| Quyết định chủ kit n, mã soát (F, ADD, SQ, SP, ST, R2…) | `sources-core.md` mục 6, 7 |

## Thứ tự hiệu lực

Định nghĩa ở `rules-core.md` mục 1:

- Khi hai file nói khác nhau, file đứng trước thắng: `rules-core.md`, `rules-database-sql.md` → `pipeline-principles-core.md`, `pipeline-database-sql.md` → `.claude/commands/qa-orchestrator.md` → `.claude/agents/*.md`; trong cùng nhóm, file topic thắng file core.
- File thua: ở kit: sửa file thua trong cùng commit; ở đồ án: không sửa `docs/qa-kit/`, ghi vào ai-log để mang về kit khi đóng đồ án.

## File trong `docs/qa-kit/`

| File | Là gì |
|---|---|
| [readme-core.md](readme-core.md) | Bản đồ các file core: quy tắc chung, nguyên tắc pipeline, bài học chung, chuẩn tài liệu, mẫu |
| [readme-database-sql.md](readme-database-sql.md) | Bản đồ các file của topic: thứ tự đọc, file nào dẫn tới file nào |
| [readme-agents.md](readme-agents.md) | Agent ở từng bước: đọc file nào, ghi file nào, quy tắc chính (file agent ở `.claude/agents/`) |
| [readme-commands.md](readme-commands.md) | Lệnh `/qa-orchestrator` (file ở `.claude/commands/`) |
| [readme-starter-database-sql.md](readme-starter-database-sql.md) | Code mẫu đã copy vào gốc repo và việc cần chỉnh |
| `*-core.md`, `*-database-sql.md` | Tài liệu kit, giữ nguyên tên file như ở kit |

## Không sửa ở đây

- Không sửa tài liệu trong `docs/qa-kit/` khi đang làm đồ án; ghi đề xuất vào `docs/ai-log.md`.
- Nhãn phiên bản kit đã copy ghi ở `CLAUDE.md` và mục #1 của `docs/ai-log.md`, cùng giá trị dòng **Phiên bản kit** ở trên.
