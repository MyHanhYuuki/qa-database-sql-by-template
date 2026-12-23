# Topic database-sql

Tài liệu và code mẫu của topic kiểm thử cơ sở dữ liệu quan hệ bằng SQL, pytest và psycopg trên PostgreSQL chạy cục bộ.

- **Pipeline**: `[0a]`, `[0]` → `[9]`; HITL #0 → #3, commit / push
- **Mã**: `DB-01` → `DB-21`, `LDB-01` → `LDB-02`, `CK-DB`
- **Topic nền**: không có (quyết định chủ kit 41)
- **Đích khi copy**: `docs/qa-kit/`, `readme-database-sql.md`; `starter/` vào gốc repo
- **Đã kiểm chứng**: chưa có đồ án đóng; lần thử môi trường với Pagila, Chinook

## Mục tiêu

- Nói đủ cho một AI mới mở đồ án cơ sở dữ liệu: chỉ kết nối đích cục bộ đã duyệt, dữ liệu mẫu tải theo URL ghim và checksum, test chạy bằng vai không superuser, oracle là bất biến có nguồn và đỏ được, lần chạy không để lại dấu.
- Topic không kéo Playwright vào đồ án: code mẫu tự đủ (Python, pytest, psycopg, vài script), không trình duyệt, không MCP.
- Quy ước link: README này và file md của topic cùng nằm ở `docs/qa-kit/` sau khi copy, nên link bằng tên trần; file core, agent, code mẫu ghi tên trong dấu `…`.

## Cách dùng

**Mở đồ án mới** (ở repo kit)

1. Đưa yêu cầu cho AI, vd "Kiểm thử luồng `<luồng>` trên bộ dữ liệu `<bộ dữ liệu>` nạp vào PostgreSQL cục bộ". AI tiếp nhận `[0a]`, ghi `intake.md` (đích, bản chụp, vai) rồi dừng ở HITL #0; chưa có kết nối nào tới CSDL.
2. Sau HITL #0: `node tools/kickoff-copy.mjs --topic=database-sql --to=<thư mục đồ án>`; điền `docs/qa-kit/setup-env-database-sql.md`; làm `CK-KICKOFF-01` → `21`; bước 0 dựng PostgreSQL bằng ảnh ghim digest, nạp bản chụp, test mẫu và đối chứng âm ([pipeline-database-sql.md](pipeline-database-sql.md) mục 4).
3. Ở repo đồ án: `/qa-orchestrator <feature>`; AI đi bước 1 → 9, dừng ở HITL #1 → #3 và cổng commit.

**Thêm feature vào đồ án đã có**

- Chạy `/qa-orchestrator <feature mới>`; bảng chạy tiếp ([pipeline-database-sql.md](pipeline-database-sql.md) mục 8.2) bắt đầu từ `[0a]` hay gộp HITL #0 vào HITL #1 khi cùng đích và cùng bản chụp.
- Dùng lại: bước 0, template, `tests/conftest.py`, `scripts/`, CI; thêm test ở `tests/test_<nhóm>.py`, migration ở `db/migrations/`. Bản chụp mới thì thêm dòng `DS-xx` ở `db/snapshots.json` và nạp lại.
- Đặt tên, đánh số: pipeline mục 7.

**Cấu trúc đồ án sau khi copy**

```text
<đồ án>/
├── CLAUDE.md, README.md            # thứ tự đọc cho AI; trang đầu cho người đọc
├── .claude/agents/, commands/      # agent của topic, lệnh /qa-orchestrator
├── .github/workflows/checks.yml    # CI: PostgreSQL service, test đơn vị, máy kiểm, test mẫu
├── docs/qa-kit/                    # file core và topic, readme-database-sql.md, bản đồ README.md
├── docs/ke-hoach-kiem-thu.md, ai-log.md
├── qa-targets.json, docker-compose.yml   # đích được phép; PostgreSQL ghim digest
├── db/                             # snapshots.json, load_snapshot.py, prep_<dataset>.sql, migrations/
├── qa-runs/<feature>/              # intake, requirement, test-cases.csv, data-plan, casebook,
│                                   # q-and-a, triage, defects, rtm, reviews/, run-results/
├── scripts/                        # migrate, run_tests, check_sql, check_docs, build_rtm, lib/
└── tests/                          # conftest.py, test_*_example.py, unit/ (test của script)
```

Cây đầy đủ và tên file chính xác: [tooling-database-sql.md](tooling-database-sql.md) mục 2.

## Agent của topic

Sơ đồ cho thấy agent của từng bước theo bảng vai ([pipeline-database-sql.md](pipeline-database-sql.md) mục 3), file chính mỗi agent ghi, cổng của người và vòng soát của qa-reviewer. Hình khối: chữ nhật = orchestrator, agent theo bước; bo tròn = qa-reviewer; hình thoi = cổng của người; lục giác = luật do orchestrator, script áp; hình bình hành = file.

```mermaid
flowchart TD
    OR["orchestrator<br/>/qa-orchestrator"]
    S0A["[0a] intake"]
    F0[/"intake.md, q-and-a.md"/]
    H0{"HITL #0: chủ dữ liệu<br/>đích, bản chụp, vai"}
    S1["[1] test-design<br/>truy vấn chỉ đọc"]
    F1[/"spec-review, viewpoint,<br/>casebook.md: bất biến"/]
    H1{"HITL #1: người duyệt<br/>bất biến, quy ước"}
    S2["[2] test-impl"]
    F2[/"test-cases.csv, data-plan.md,<br/>casebook.md: truy vấn"/]
    H2{"HITL #2: QA lead, chủ dữ liệu<br/>TC, test phá huỷ"}
    S3["[3] script-gen-sql<br/>lần nháp, đối chứng âm"]
    F3[/"tests/test_nhóm.py"/]
    GD{{"Luật trước lần chạy chính thức<br/>check_sql, ba nhãn cổng"}}
    S4["[4] executor-sql<br/>CSDL mới, baseline"]
    FR[/"run-results/run-UTC.json,<br/>triage.md"/]
    S5["[5] script-gen-sql<br/>khi có script-issue"]
    H3{"HITL #3: QA lead<br/>bug, data-issue, spec-gap"}
    S6["[6] bug-reporter"]
    F6[/"defects.md, repro.sql"/]
    F7[/"rtm.md"/]
    QR(["qa-reviewer: sau mỗi bước, [8], [9]<br/>họ chung, CK-DB"])
    HC{"Cổng commit / push<br/>chủ repo"}
    OR -- "gọi theo bước" --> S0A
    S0A --> F0 --> H0 --> S1 --> F1 --> H1 --> S2 --> F2 --> H2 --> S3 --> F3 --> GD
    GD -- "đạt" --> S4
    S4 --> FR
    S4 -. "script-issue" .-> S5
    S5 -. "code đã sửa, nháp lại" .-> S4
    FR -- "real-bug, data-issue" --> H3 --> S6 --> F6
    F6 -- "[7] orchestrator: build_rtm.py" --> F7
    OR -- "gọi soát đầu ra" --> QR
    QR -. "Phải làm lại, tối đa 1 lần" .-> OR
    F7 -- "[8] review cuối" --> QR
    QR -- "review-final.md" --> HC

    classDef agent fill:#E1F5EE,stroke:#1D9E75,color:#1b1b1b
    classDef review fill:#E8E6FA,stroke:#6a5fc9,color:#1b1b1b
    classDef human fill:#FAEEDA,stroke:#BA7517,color:#1b1b1b
    classDef file fill:#FAECE7,stroke:#D85A30,color:#1b1b1b
    class OR,S0A,S1,S2,S3,GD,S4,S5,S6 agent
    class QR review
    class H0,H1,H2,H3,HC human
    class F0,F1,F2,F3,FR,F6,F7 file
```

Đọc sơ đồ:

- `run_tests.py --official` kiểm lại ba nhãn `Chốt HITL #0` (`intake.md`), `Chốt HITL #1` (`q-and-a.md`), `Chốt HITL #2` (`data-plan.md`) trước khi kết nối; thiếu nhãn thì dừng (DB-20; [pipeline-database-sql.md](pipeline-database-sql.md) mục 5.1).
- Topic không có healer: vòng `[5]` là script-gen-sql sửa code test, tối đa 2 vòng mỗi TC (pipeline mục 3).
- Bước 7 không có dòng riêng trong bảng vai ngoài orchestrator: `rtm.md` sinh bằng `python scripts/build_rtm.py <feature>`, chỉ từ lần chạy chính thức hợp lệ ([tooling-database-sql.md](tooling-database-sql.md) mục 4).
- Vòng đời dữ liệu của một test, ba lớp dữ liệu, migration lên / xuống / lên: pipeline mục 2; việc cấm của từng agent: mục 3.

## Cấu trúc vận hành

Sơ đồ cho thấy những gì chạy trên máy trong một lần chạy chính thức: phiên AI, script, máy kiểm, PostgreSQL trong Docker, kết quả. Hình khối: hình thoi = người; chữ nhật = phiên AI, script, container đang chạy; lục giác = máy kiểm (cho qua hay chặn); bo tròn = kiểm tra trên CI; hình bình hành = file, thư mục, CSDL; subgraph = máy, Docker, repo, CI.

```mermaid
flowchart LR
    NG{"Người duyệt<br/>HITL, commit / push"}
    subgraph MAY["Máy chạy test"]
        AI["Phiên Claude Code<br/>/qa-orchestrator, agent"]
        subgraph REPO["Repo đồ án"]
            LS["load_snapshot.py<br/>SHA-256, ON_ERROR_STOP"]
            RT["run_tests.py<br/>--draft / --official, pytest"]
            RTM["build_rtm.py"]
            GK{{"qa-targets.json, ba nhãn cổng,<br/>check_sql, baseline"}}
            SN[/"db/snapshots.json,<br/>tải về: không commit"/]
            OUT[/"qa-runs/feature/:<br/>run-results/, rtm.md"/]
        end
        subgraph DK["Docker"]
            PG["PostgreSQL 18.7 + pgvector<br/>ảnh ghim digest, cổng 127.0.0.1"]
            TPL[/"template: IS_TEMPLATE,<br/>ALLOW_CONNECTIONS false"/]
            CL[/"CSDL dùng một lần<br/>vai qa_test"/]
        end
    end
    subgraph CI["CI: checks.yml"]
        CK(["PostgreSQL service ghim digest,<br/>test đơn vị, máy kiểm, test mẫu"])
    end
    NG -- "duyệt, quyết định" --> AI
    AI -- "chạy" --> LS
    AI -- "chạy" --> RT
    AI -- "chạy" --> RTM
    SN -- "URL ghim, SHA-256" --> LS
    LS -- "vai postgres: nạp, chuẩn bị" --> TPL
    RT -- "kiểm trước khi kết nối" --> GK
    GK -- "đạt: CREATE DATABASE … TEMPLATE" --> CL
    TPL --> CL
    PG --- TPL
    RT -- "ghi run-UTC.json" --> OUT
    RTM -- "đọc run-results/, ghi rtm.md" --> OUT
    CK -. "CSDL của chính CI,<br/>không tới máy khác" .-> OUT

    classDef agent fill:#E1F5EE,stroke:#1D9E75,color:#1b1b1b
    classDef review fill:#E8E6FA,stroke:#6a5fc9,color:#1b1b1b
    classDef human fill:#FAEEDA,stroke:#BA7517,color:#1b1b1b
    classDef file fill:#FAECE7,stroke:#D85A30,color:#1b1b1b
    class AI,LS,RT,RTM,GK,PG agent
    class CK review
    class NG human
    class SN,OUT,TPL,CL file
```

Đọc sơ đồ:

- `run_tests.py` không đạt điều kiện (host ngoài `qa-targets.json`, nhãn cổng chưa điền ở lần chính thức) thì không kết nối tới CSDL; lần nạp dừng khi SHA-256 khác (DB-13, DB-14, DB-20).
- Mỗi lần chính thức sao một CSDL dùng một lần từ template bằng vai test, đếm baseline trước và sau, lệch thì lần chạy không hợp lệ; template không bao giờ nhận kết nối của test (DB-15, DB-17; [tooling-database-sql.md](tooling-database-sql.md) mục 4).
- Lần nháp `--draft` ghi ra thư mục nháp, không vào `run-results/`; test gọi migration qua fixture `migrate`, `run_tests.py` chạy `migrate.py` với vai chủ đối tượng, pytest không có mật khẩu vai đó (tooling mục 4).
- Khám phá ở bước 1 chỉ qua `python scripts/explore.py <dataset> <file.sql>`: CSDL dùng một lần, vai test, chỉ đọc (tooling mục 4).
- CI dựng PostgreSQL service của chính nó trên runner, nạp bản chụp, chạy nháp mọi feature, so `rtm.md` sinh lại với bản commit; không kết nối tới máy hay CSDL khác (quyết định chủ kit 42; [pipeline-database-sql.md](pipeline-database-sql.md) mục 12).

## File

| File | Là gì | Dùng khi nào | Ai đọc | Ai ghi |
|---|---|---|---|---|
| `pipeline-database-sql.md` | Bước, bảng vai (agent phải copy), 4 sơ đồ (luồng chính, vòng đời dữ liệu của một test, ba lớp dữ liệu, migration lên / xuống / lên), bảng cổng, nhãn phân loại, cách báo đạt sai, bảng chạy tiếp, định nghĩa xong | Mở đồ án; mỗi feature | Orchestrator, mọi agent, người duyệt | Người giữ kit |
| `rules-database-sql.md` | Quy tắc `DB-01` → `DB-21` | Mọi bước | Mọi agent, qa-reviewer | Người giữ kit |
| `lessons-learned-database-sql.md` | Bài học `LDB-01` → `LDB-02` và bài học đã có mã áp cho topic | Trước mỗi lượt soát, trước khi viết fixture, nạp bản chụp | qa-reviewer, test-design, script-gen-sql, executor-sql | Người giữ kit, sau mỗi đồ án |
| `checklist-database-sql.md` | Họ checklist `CK-DB-01` → `CK-DB-21` của qa-reviewer | Mỗi lượt soát | qa-reviewer | Người giữ kit |
| `setup-env-database-sql.md` | Phiếu môi trường: hệ CSDL và bản, đích, bản chụp và checksum, vai và quyền, dữ liệu giả, người duyệt test phá huỷ | Trước bước 0 | AI mở đồ án | Chủ đồ án điền ở bản copy |
| `tooling-database-sql.md` | Công nghệ ghim bản, cây thư mục, dựng môi trường, lệnh và hợp đồng script, khuôn file, việc cần chỉnh khi dùng CSDL khác, bảng công cụ của agent, nâng PostgreSQL | Bước 0; khi chạy, khi phân tích | Mọi agent, người dựng dự án | Người giữ kit |
| `template-casebook-database-sql.md` | Khung `casebook.md`: bất biến, truy vấn vi phạm, truy vấn kỳ vọng độc lập, đối chứng âm | Bước 1, 2, 3 | test-design, test-impl, script-gen-sql, qa-reviewer | Đồ án điền; kit giữ khung |
| `glossary-database-sql.md` | Thuật ngữ CSDL, giao dịch, đồng thời, migration, bản chụp | Gặp thuật ngữ lạ | Mọi người | Người giữ kit |
| `starter/` | Code mẫu: compose, nạp bản chụp, migration, fixture, script chạy test, máy kiểm SQL, máy kiểm tài liệu, RTM, CI, test mẫu, test đơn vị | Bước 0 | Người dựng dự án | Người giữ kit; đồ án chỉnh bản copy |

## Thứ tự đọc và file nào dẫn tới file nào

Sơ đồ cho thấy file của topic đọc sau file core. Hình khối: hình bình hành = file; chữ nhật = agent, lệnh.

```mermaid
flowchart TD
    subgraph CORE["core"]
        RC[/"rules-core.md"/]
        PP[/"pipeline-principles-core.md"/]
        LC[/"lessons-learned-core.md"/]
    end
    subgraph TOP["topic database-sql"]
        SE[/"setup-env"/]
        CB[/"template-casebook"/]
        PL[/"pipeline"/]
        RU[/"rules"/]
        LL[/"lessons-learned"/]
        TO[/"tooling, starter/"/]
        CK[/"checklist"/]
    end
    OR["/qa-orchestrator và agent"]
    RC --> RU
    LC --> LL
    PP --> PL
    SE --> TO
    PL -- "bảng vai" --> OR
    CB --> OR
    RU --> OR
    LL --> OR
    CK --> OR

    classDef agent fill:#E1F5EE,stroke:#1D9E75,color:#1b1b1b
    classDef review fill:#E8E6FA,stroke:#6a5fc9,color:#1b1b1b
    classDef human fill:#FAEEDA,stroke:#BA7517,color:#1b1b1b
    classDef file fill:#FAECE7,stroke:#D85A30,color:#1b1b1b
    class OR agent
    class RC,PP,LC,SE,CB,PL,RU,LL,TO,CK file
```

Đọc sơ đồ:

- Quy tắc và bài học đọc theo thứ tự core → topic này; quy tắc của topic thắng khi trái, lý do ghi trong khối.
- Mở đồ án: phiếu setup-env trước, rồi tooling và code mẫu; khung sổ truy vấn đối soát dùng ở bước 1, 2, 3.

Thứ tự đọc dạng danh sách:

1. Mở đồ án: `kickoff-checklist-core.md` → [setup-env-database-sql.md](setup-env-database-sql.md) → [tooling-database-sql.md](tooling-database-sql.md) → `readme-starter-database-sql.md`.
2. Mỗi feature: `rules-core.md` → [rules-database-sql.md](rules-database-sql.md); `pipeline-principles-core.md` → [pipeline-database-sql.md](pipeline-database-sql.md); `lessons-learned-core.md` → [lessons-learned-database-sql.md](lessons-learned-database-sql.md); [template-casebook-database-sql.md](template-casebook-database-sql.md) ở bước 1.
3. Khi cần: [glossary-database-sql.md](glossary-database-sql.md), [checklist-database-sql.md](checklist-database-sql.md).

## Liên hệ với thư mục khác

- `agents/`: `intake`, 5 agent của bảng vai (gồm `script-gen-sql`, `executor-sql`, agent mới của topic), `qa-reviewer`, `project-manager`; bảng công cụ của agent ở tooling mục 7 (topic không có file `mcp-`).
- `commands/`: `qa-orchestrator-database-sql.md` (copy thành `/qa-orchestrator`).
- `topics/web-api-playwright/`, `topics/performance-k6/`: không phải topic nền; quy tắc gốc (`PW-nn`) được trích ở dòng **Nguồn** và viết lại trong khối.

## Nguồn

- Khuôn file: `topics/README.md` của kit (chỉ ở kit) mục "Khuôn file của một topic"; dàn ý theo hướng dẫn PM v0.2 mục 2.3 và hướng dẫn QA v0.2 mục 5 (bản lưu ở `reviews/`, chỉ ở kit); quyết định chủ kit 27, 36, 39.
- Sơ đồ agent và vận hành: bảng vai, thẻ bước và bảng cổng ở pipeline mục 3 → 5; tooling mục 2 → 4; code mẫu (`load_snapshot.py`, `run_tests.py`, `build_rtm.py`, `docker-compose.yml`, `.github/workflows/checks.yml`).
- Chuẩn trích: ISTQB không có giáo trình riêng về CSDL (danh sách chứng chỉ trên istqb.org đọc 2026-12-23); kỹ thuật thiết kế theo CTFL v4.0.1 mục 4.2; ISO/IEC 25012:2008 chỉ nhắc tên ([sources-core.md](sources-core.md) mục 2.13).
- File hoãn (hướng dẫn tự động hoá, kế hoạch test mẫu, khung requirement riêng): `BACKLOG.md` của kit (chỉ ở kit), BL-64.
