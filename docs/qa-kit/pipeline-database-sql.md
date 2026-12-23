# Pipeline kiểm thử cơ sở dữ liệu SQL (pipeline-database-sql)

Các bước, agent, cổng duyệt và điều kiện xong của pipeline kiểm thử cơ sở dữ liệu quan hệ bằng SQL, pytest và psycopg trên PostgreSQL chạy cục bộ.

- **Agent tham gia**: test-design, test-impl, script-gen-sql, executor-sql, bug-reporter, qa-reviewer, project-manager + lệnh `/qa-orchestrator`
- **Bước**: `[0a]`, `[0]` → `[9]`; HITL #0 → #3, commit / push
- **Mã topic**: `DB-nn` (quy tắc), `LDB-nn` (bài học)
- **Tác động lên đích**: có (lệnh ghi, migration); đích mặc định chỉ cục bộ
- **Nguyên tắc chung**: [pipeline-principles-core.md](pipeline-principles-core.md)

## Quy ước

- Câu không gắn nhãn là quy tắc của kit đã chốt (quyết định chủ kit 24 → 30, 36, 40 → 42) hoặc luật chung của core; câu từ nguồn O hay ý của kit chưa chạy ở đồ án thật gắn nhãn cuối câu `(Khuyến nghị; <nguồn>)`.
- **Số bước** theo khung chung ([pipeline-principles-core.md](pipeline-principles-core.md) mục 10); topic không có bước phụ. Bước `[5]` là vòng sửa code test của script-gen-sql (không có healer).
- Lệnh, thư mục là của code mẫu ([tooling-database-sql.md](tooling-database-sql.md) mục 2, 3, 4); dữ liệu mẫu là Pagila và Chinook nạp vào PostgreSQL 18.7 chạy cục bộ bằng Docker.
- Topic không có topic nền: không copy Playwright, quy tắc `PW-nn` hay code mẫu web; quy tắc cần dùng đã viết lại trong `rules-database-sql.md` (quyết định chủ kit 41).
- Mức phát hiện của review viết bằng chữ (Nghiêm trọng, Lớn, Nhỏ, Nghi ngờ); severity của bug (Critical / High / Medium / Low) là thang khác.
- "CSDL" là cơ sở dữ liệu; "bản chụp" là file dữ liệu mẫu ghim URL và SHA-256 (`DS-xx`); "template" là CSDL mẫu nạp từ bản chụp, nguồn sao cho mọi CSDL dùng một lần ([glossary-database-sql.md](glossary-database-sql.md)).
- **Hình khối trong sơ đồ**: chữ nhật = agent, script hoặc việc tính; bo tròn = qa-reviewer; hình thoi = cổng của người; lục giác = rẽ nhánh do orchestrator, agent hay script quyết; hình bình hành = file, CSDL.

## 1. Tóm tắt; vai trò và mục tiêu của AI

Pipeline gồm agent `intake` ở `[0a]`, 5 agent theo bước (test-design, test-impl, script-gen-sql, executor-sql, bug-reporter), qa-reviewer soát sau mỗi bước, project-manager soát cấp dự án lúc mở đồ án và cuối đợt, và lệnh `/qa-orchestrator`; agent chỉ trao đổi qua file trong `qa-runs/<feature>/`.

Khác topic web ở sáu chỗ:

1. Bước 0 nạp bản chụp có checksum vào template và ghi baseline số dòng mỗi bảng; mọi lần chạy chính thức bắt đầu từ CSDL mới sao từ template (DB-13, DB-15).
2. Test basis là bất biến nghiệp vụ `INV-nn` có nguồn đã duyệt; oracle là truy vấn vi phạm trả chỉ dòng sai, kèm đối chứng âm đã đỏ, ghi ở `casebook.md` (DB-03, DB-19).
3. Kế hoạch dữ liệu ba lớp là đầu ra bắt buộc của bước 2; mỗi test case ghi lớp dữ liệu và cách cô lập (DB-18).
4. Không có trình duyệt, không có MCP: test-design khám phá bằng truy vấn chỉ đọc qua `scripts/explore.py`, kết quả ra thư mục nháp.
5. Sau mỗi lần chạy kiểm "không để lại dấu": baseline sau bằng trước, lệch thì lần chạy không hợp lệ (DB-17); không có nhãn `flaky`, test đồng thời báo x/N (DB-06).
6. Bug report kèm SQL tái hiện tối thiểu chạy được trên CSDL mới từ bản chụp (DB-21).

### Vai trò và mục tiêu

Vai của AI: **QA dữ liệu kiêm Automation Engineer** (nắm ISTQB CTFL v4.0.1 mục 4.2 kỹ thuật hộp đen, tài liệu PostgreSQL 18 về ràng buộc, giao dịch, khoá, template database). Mục tiêu của một feature:

1. Bất biến có nguồn, kế hoạch dữ liệu đã duyệt, test case truy vết được tới AC và `INV-nn`.
2. Test pytest chạy bằng vai không superuser trong giao dịch rollback hay trên CSDL dùng một lần; mỗi truy vấn vi phạm có đối chứng âm đã đỏ.
3. Kết luận từ lần chạy chính thức hợp lệ (cổng đã chốt, baseline sau bằng trước, hồ sơ đủ); bug tái hiện được bằng SQL trên bản chụp.

Phạm vi: schema và ràng buộc; logic trong CSDL (function, trigger, view); truy vấn nghiệp vụ và báo cáo; giao dịch và đồng thời; migration lên / xuống / lên; chất lượng dữ liệu và đối soát; quyền của vai. Ngoài phạm vi: tối ưu truy vấn sâu (chỉ đọc `EXPLAIN`), sao lưu và khôi phục thảm hoạ, CSDL NoSQL, CSDL thật hay dùng chung của tổ chức.

## 2. Sơ đồ luồng

### 2.1 Luồng chính

Sơ đồ cho thấy thứ tự bước, cổng của người và vòng sửa code test.

```mermaid
flowchart TD
    IN["[0a] intake"]
    H0{"HITL #0<br/>đích, bản chụp, vai"}
    S0["[0] dựng dự án<br/>nạp bản chụp, baseline"]
    TD["[1] test-design<br/>bất biến, câu hỏi"]
    H1{"HITL #1<br/>bất biến, quy ước"}
    TI["[2] test-impl<br/>TC, kế hoạch dữ liệu"]
    H2{"HITL #2<br/>TC, test phá huỷ"}
    SG["[3] script-gen-sql<br/>đối chứng âm đỏ ở bản nháp"]
    LR{{"Luật trước lần<br/>chạy chính thức"}}
    EX["[4] executor-sql<br/>CSDL mới, baseline sau"]
    FX["[5] script-gen-sql<br/>sửa code test"]
    H3{"HITL #3<br/>bug, data-issue"}
    BR["[6] bug-reporter<br/>SQL tái hiện"]
    RT["[7] RTM"]
    RV(["[8] review cuối"])
    CM{"Commit / push"}
    IN --> H0
    H0 -- "duyệt" --> S0
    S0 --> TD --> H1 --> TI --> H2 --> SG --> LR
    LR -- "không còn Nghiêm trọng / Lớn" --> EX
    EX -. "script-issue" .-> FX
    FX -. "chạy lại" .-> EX
    EX -- "real-bug, data-issue, spec-gap" --> H3 --> BR --> RT
    EX -- "không có bug" --> RT
    RT --> RV --> CM

    classDef agent fill:#E1F5EE,stroke:#1D9E75,color:#1b1b1b
    classDef review fill:#E8E6FA,stroke:#6a5fc9,color:#1b1b1b
    classDef human fill:#FAEEDA,stroke:#BA7517,color:#1b1b1b
    classDef file fill:#FAECE7,stroke:#D85A30,color:#1b1b1b
    class IN,S0,TD,TI,SG,EX,FX,BR,RT,LR agent
    class RV review
    class H0,H1,H2,H3,CM human
```

Đọc sơ đồ:

- Không kết nối nào tới CSDL trước dòng `Chốt HITL #0` (C-47); `run_tests.py --official` kiểm lại ba nhãn `Chốt HITL #0`, `#1`, `#2` trước khi kết nối (mục 5.1).
- Vòng sửa code test tối đa 2 vòng mỗi TC ([pipeline-principles-core.md](pipeline-principles-core.md) mục 12.4); qa-reviewer soát sau mỗi bước, sơ đồ không vẽ để gọn.
- Lần chạy có baseline lệch không chấm test nào, quay về `[4]` sau khi xử lý nguyên nhân (mục 6.1).

### 2.2 Vòng đời dữ liệu của một test

Sơ đồ cho thấy một test đi từ CSDL dùng một lần, qua giao dịch của fixture, tới rollback và phép so baseline của lần chạy.

```mermaid
sequenceDiagram
    participant RT as run_tests.py
    participant PY as pytest, conftest.py
    participant T as Test
    participant DB as CSDL dùng một lần (vai qa_test)
    RT->>DB: CREATE DATABASE từ template (kết nối autocommit)
    RT->>DB: đếm baseline trước mỗi bảng
    RT->>PY: chạy bộ test
    PY->>DB: mở kết nối, autocommit tắt, lệnh đầu mở giao dịch ngoài
    PY->>PY: kiểm kết nối đang trong giao dịch
    PY->>T: đưa kết nối
    T->>DB: chuẩn bị dữ liệu lớp 3
    T->>DB: thao tác trên đối tượng đang test
    T->>DB: kiểm: oracle độc lập, đối chứng âm
    PY->>DB: ROLLBACK
    RT->>DB: đếm baseline sau, so với trước
    alt lệch
        RT-->>RT: lần chạy không hợp lệ, thoát khác 0
    else khớp
        RT-->>RT: ghi run-UTC.json
    end
    RT->>DB: DROP DATABASE
```

Đọc sơ đồ:

- Fixture tự mở giao dịch ngoài và kiểm trạng thái, vì `with conn.transaction()` khi chưa có giao dịch ngoài sẽ commit lúc ra khối (DB-16, LDB-01); khối đó trong test chỉ là savepoint.
- Sequence không quay lui khi rollback: baseline so số dòng và mã băm nội dung của mọi bảng trong mọi schema người dùng, không so giá trị sequence (DB-17).
- Test cần commit thật (hai kết nối, migration) dùng CSDL dùng một lần riêng, xoá sau test; CSDL chính của lần chạy vẫn qua phép so baseline (DB-16). Tên fixture, thứ tự dọn: [tooling-database-sql.md](tooling-database-sql.md) mục 4.

### 2.3 Ba lớp dữ liệu và ai được ghi

Sơ đồ cho thấy ba lớp dữ liệu của cột `data_layer` (`snapshot`, `transaction`, `disposable`), CSDL của mỗi lớp và script hay vai được ghi vào đó.

```mermaid
flowchart LR
    DS[/"Bản chụp DS-xx<br/>URL ghim, SHA-256"/]
    LD["load_snapshot.py<br/>vai postgres"]
    TP[/"Template<br/>khoá kết nối"/]
    RC[/"Bản sao của lần chạy<br/>chủ: qa_test"/]
    DC[/"CSDL dùng một lần<br/>qa_tmp_…"/]
    SN["snapshot<br/>test chỉ đọc"]
    TX["transaction<br/>giao dịch ngoài, rollback"]
    CM["disposable<br/>test cần commit"]
    MG["migrate.py qua fixture migrate<br/>vai postgres"]
    HD{"HITL #2<br/>test phá huỷ"}
    RB{{"run_tests.py<br/>baseline trước = sau"}}
    DS -- "kiểm SHA-256, nạp" --> LD --> TP
    TP -- "CREATE DATABASE … TEMPLATE" --> RC
    TP -- "fixture disposable" --> DC
    SN -- "đọc" --> RC
    TX -- "ghi, không commit" --> RC
    CM -- "ghi, commit, xoá cuối test" --> DC
    MG -- "lên / xuống / lên" --> DC
    HD -. "duyệt" .-> CM
    RC --> RB
    DC -. "còn sót thì invalid-leak" .-> RB

    classDef agent fill:#E1F5EE,stroke:#1D9E75,color:#1b1b1b
    classDef review fill:#E8E6FA,stroke:#6a5fc9,color:#1b1b1b
    classDef human fill:#FAEEDA,stroke:#BA7517,color:#1b1b1b
    classDef file fill:#FAECE7,stroke:#D85A30,color:#1b1b1b
    class LD,SN,TX,CM,MG,RB agent
    class HD human
    class DS,TP,RC,DC file
```

Đọc sơ đồ:

- Template chỉ `load_snapshot.py` ghi; template khoá kết nối (`ALLOW_CONNECTIONS false`), test không bao giờ kết nối vào template (DB-15).
- `snapshot` và `transaction` dùng bản sao của lần chạy qua fixture `pagila`, `chinook`; `transaction` rollback cuối test, baseline sau phải bằng trước (DB-16, DB-17).
- `disposable` dùng CSDL riêng của test, xoá cuối test; dữ liệu chung của nhiều test cần commit tạo trong CSDL đó, không ở bản sao của lần chạy (DB-11, DB-18).
- Migration trên bảng của dữ liệu mẫu chạy bằng vai chủ đối tượng (`postgres`) do `run_tests.py` giữ mật khẩu, test gọi qua fixture `migrate` (DB-02).

### 2.4 Migration lên, xuống, lên lại

Sơ đồ cho thấy các trạng thái của một CSDL dùng một lần khi test một migration và phép so ở mỗi bước.

```mermaid
stateDiagram-v2
    state "V0: CSDL mới từ template" as V0
    state "V1: sau lên lần 1" as V1
    state "V0': sau xuống" as V0B
    state "V1': sau lên lần 2" as V1B
    state "Dừng, xoá CSDL" as ERR
    [*] --> V0: ghi phiên bản schema, số dòng, tổng, băm
    V0 --> V1: up.sql, lock_timeout
    V1 --> V0B: down.sql
    V0B --> V1B: up.sql lần 2
    V1B --> [*]: so với V1, xoá CSDL
    V0 --> ERR: lỗi hay quá hạn
    V1 --> ERR: kiểu, ràng buộc, dữ liệu sai
    V0B --> ERR: khác V0 ngoài luật đã ghi
```

Đọc sơ đồ:

- Sau mỗi bước so phiên bản schema, số dòng, tổng và băm theo nhóm của cột quan trọng; đếm giống nhau chưa đủ (DB-07).
- V0' so với V0 theo luật ở `data-plan.md`: backfill bằng `UPDATE` trên bảng có trigger `last_updated` đổi `last_update` của mọi dòng, bước xuống không trả lại; luật ghi rõ so có hay không có cột đó. (Khuyến nghị; K lần thử môi trường 2026-12-23)
- Lệnh: fixture `migrate("up", db)`, `migrate("down", db)` trong test; thử tay `python scripts/migrate.py up --db=<bản sao>`, `python scripts/migrate.py down --db=<bản sao>`; test mẫu `tests/test_migration_example.py` ([tooling-database-sql.md](tooling-database-sql.md) mục 4).

## 3. Agent tham gia và bảng vai

Bảng này là danh sách agent phải copy sang đồ án, cùng agent `intake` luôn copy. Việc chi tiết ở file agent (`.claude/agents/<tên>.md`); thẻ bước ở mục 4 nêu phần riêng của topic cho agent chung.

| Bước | Agent | Vào | Ra | Kiểm trước khi giao | Không được |
|---|---|---|---|---|---|
| 0a | intake | lời yêu cầu, tài liệu | `intake.md`, `q-and-a.md` mục "Tiếp nhận" | Mọi ô có nguồn hay `Giả định` / `Thiếu`; đích dạng `host:cổng` cục bộ; bản chụp có URL ghim, giấy phép | Kết nối CSDL, chép bí mật |
| 1 | test-design | requirement, `intake.md` | `spec-review.md`, `viewpoint.csv` (cột `invariant`), `casebook.md` mục bất biến, `q-and-a.md` | Mỗi `INV-nn` có nguồn hay câu hỏi; số bất thường đếm được thành câu hỏi, không thành oracle | Ghi vào CSDL; đặt bất biến thay người duyệt |
| 2 | test-impl | bất biến đã duyệt, `viewpoint.csv` | `test-cases.csv` (cột `object`, `data_layer`, `invariant`), `data-plan.md`, `casebook.md` (truy vấn vi phạm, đối chứng âm, truy vấn kỳ vọng độc lập) | Mỗi `INV-nn` trong phạm vi có ≥ 1 TC và một đối chứng âm; mỗi TC có lớp dữ liệu | Dùng câu SQL đang test làm kỳ vọng |
| 3 | script-gen-sql | TC, `data-plan.md`, `casebook.md` đã duyệt | `tests/test_<nhóm>.py`, SQL tham số hoá, migration của đồ án; ghi chép lần chạy nháp | `pytest tests/unit`, `check_sql.py`, `check_docs.py` 0 lỗi; lần nháp: đối chứng âm đỏ, baseline khớp | Chạy `--official`; kết nối superuser; sửa bất biến |
| 4 | executor-sql | test, phạm vi do orchestrator giao | `run-results/run-<UTC>.json`, `triage.md` | Ba nhãn cổng đã điền; CSDL mới từ bản chụp; baseline sau = trước; số test chạy so số TC | Sửa test, sửa kỳ vọng, viết bug report |
| 5 | script-gen-sql | TC `script-issue` | code test đã sửa, mục "Sửa code test" của `triage.md` | Lần nháp lại; `check_sql.py` 0 lỗi | Đổi kỳ vọng, bỏ đối chứng âm |
| 6 | bug-reporter | bug đã duyệt ở HITL #3 | `defects.md`, SQL tái hiện | Tái hiện ≥ 2 lần trên CSDL mới từ bản chụp, cách khác code test | Đổi severity đã duyệt |
| 7 | orchestrator | `test-cases.csv`, `run-results/`, `defects.md` | `rtm.md` (`python scripts/build_rtm.py <feature>`) | Không TC nào "đạt" khi không có lần chạy chính thức hợp lệ | Làm RTM bằng tay |
| sau mỗi bước, 8, 9 | qa-reviewer | đầu ra của bước | `reviews/review-<bước>.md` | Họ chung và họ `CK-DB` | Sửa file của bước khác |
| mở đồ án, 9 | project-manager | kế hoạch test, báo cáo | `reviews/pm/<yyyymmdd>-<chủ đề>.md` | Phạm vi, rủi ro dự án, nhất quán tài liệu | Sửa file của bước |

- Topic không có healer: lỗi testware về script-gen-sql, tối đa 2 vòng mỗi TC ([pipeline-principles-core.md](pipeline-principles-core.md) mục 12.4).
- Gợi ý model theo loại việc: [pipeline-principles-core.md](pipeline-principles-core.md) mục 1.2.

## 4. Các bước

Mỗi bước gọi qa-reviewer sau khi xong, theo [pipeline-principles-core.md](pipeline-principles-core.md) mục 4; máy kiểm của topic (`python scripts/check_docs.py`, `python scripts/check_sql.py`) chạy trước mỗi lượt soát.

### Bước 0a: intake → HITL #0

| Trường | Nội dung |
|---|---|
| Agent | intake (luật cổng: [pipeline-principles-core.md](pipeline-principles-core.md) mục 3.2; khung: [template-intake-core.md](template-intake-core.md)) |
| Đầu ra | `intake.md`, `q-and-a.md` mục "Tiếp nhận"; mục đích và dữ liệu của `intake.md` theo [setup-env-database-sql.md](setup-env-database-sql.md) mục 1, 2 |
| Orchestrator kiểm | Đích chỉ cục bộ (`127.0.0.1`, tên dịch vụ Docker); bản chụp có URL ghim, SHA-256, giấy phép; dữ liệu giả; người duyệt test phá huỷ đã có hay là câu hỏi |
| Review | `reviews/review-intake.md` (CK-INT) |
| Cổng | HITL #0; feature sau cùng đích, cùng bản chụp, không câu blocking: gộp vào HITL #1 |
| Xong khi | `intake.md` có `Chốt HITL #0`; đích vào `qa-targets.json` |

- Hai dòng hệ thống được test: bộ dữ liệu mẫu công khai để người đọc tham khảo (repo, giấy phép) và môi trường chạy test (PostgreSQL cục bộ nạp từ bản chụp ghim) ([doc-standard-core.md](doc-standard-core.md) mục 15 quy tắc 6).

### Bước 0: Dựng dự án

| Trường | Nội dung |
|---|---|
| Việc | Copy kit; dựng PostgreSQL bằng `docker-compose.yml` (ảnh ghim digest, cổng chỉ trên `127.0.0.1`); tải và nạp bản chụp vào template, ghi baseline; chỉnh code mẫu theo [tooling-database-sql.md](tooling-database-sql.md) mục 6 |
| Lệnh | Dựng môi trường theo [tooling-database-sql.md](tooling-database-sql.md) mục 3; `python db/load_snapshot.py`; `pytest tests/unit`; `python scripts/check_sql.py`; `python scripts/check_docs.py`; test mẫu chạy nháp trên feature mẫu của code mẫu: `python scripts/run_tests.py example --draft` |
| Xong khi | SHA-256 khớp, nạp thoát 0, baseline ghi được; test mẫu đạt và đối chứng âm của test đối soát mẫu đỏ (C-02); một host ngoài `qa-targets.json` bị từ chối; CI xanh |

- Ca kiểm âm của bước 0: sửa một byte của bản chụp đã tải thì `load_snapshot.py` dừng vì SHA-256 khác; đổi host kết nối sang host lạ thì script từ chối trước khi kết nối (DB-13, DB-14).
- Nạp đầy đủ chỉ một lần mỗi container hay khi đổi bản chụp (khoảng 5–6 giây với Pagila); sao CSDL từ template khoảng 0,1–0,25 giây. (Khuyến nghị; K lần thử môi trường 2026-12-23)
- Docker gọi từ script hay đặt `MSYS_NO_PATHCONV=1` trên Git Bash, vì Git Bash đổi đường dẫn trong tham số của container ([tooling-database-sql.md](tooling-database-sql.md) mục 3). (Khuyến nghị; K lần thử môi trường 2026-12-23)

### Bước 1: test-design → HITL #1

| Trường | Nội dung |
|---|---|
| Hoạt động ISTQB | Phân tích test (CTFL v4.0.1 mục 1.4.1); kỹ thuật ở mục 4.2 |
| Đầu ra | `spec-review.md` (đối tượng CSDL: bảng, ràng buộc, function, trigger, view; quan sát `O-xx`), `viewpoint.csv` (cột `invariant`), `casebook.md` mục bất biến theo [template-casebook-database-sql.md](template-casebook-database-sql.md), `q-and-a.md` |
| Khám phá | Chỉ truy vấn chỉ đọc (`SELECT`, đọc catalog, `EXPLAIN` không `ANALYZE`) bằng `python scripts/explore.py <dataset> <file.sql>`: CSDL dùng một lần, vai test, chỉ đọc, rollback; kết quả ra `test-results/explore/` ([tooling-database-sql.md](tooling-database-sql.md) mục 4) |
| Máy kiểm | `python scripts/check_docs.py` 0 lỗi |
| Orchestrator kiểm | Mỗi `INV-nn` có câu kiểm được và nguồn (requirement, `Qn`) hay câu hỏi; điểm mơ hồ (NULL, làm tròn tiền, múi giờ, collation) thành câu hỏi |
| Review | `reviews/review-test-design.md` (CK-DB-01, 02, 10, 11, 21) |
| Cổng | HITL #1: người duyệt requirement hay chủ dữ liệu chốt bất biến, quy ước, kỳ vọng của truy vấn |
| Xong khi | `q-and-a.md` có `Chốt HITL #1` |

- Số bất thường đếm được trên dữ liệu mẫu (vd thanh toán trước ngày thuê, bản đĩa có hai lượt thuê mở) là quan sát `O-xx` và câu hỏi, không phải bất biến hay bug, cho tới khi người duyệt trả lời (C-09; DB-03).
- `EXPLAIN ANALYZE` chạy thật câu lệnh: chỉ dùng cho câu chỉ đọc, hay bọc trong giao dịch rollback. (Khuyến nghị; O PostgreSQL 18 mục 14.1)
- Bảng phủ: đối tượng CSDL × loại kiểm (ràng buộc, logic trong CSDL, truy vấn, giao dịch, đồng thời, migration, quyền); ô ngoài phạm vi ghi lý do (quyết định chủ kit 36; CK-DB-21).

### Bước 2: test-impl → HITL #2

| Trường | Nội dung |
|---|---|
| Đầu ra | `test-cases.csv` (khuôn ở [tooling-database-sql.md](tooling-database-sql.md) mục 5, thêm cột `object`, `data_layer`, `invariant`), `data-plan.md` (ba lớp, cách cô lập, luật cột đổi theo trigger, test phá huỷ), `casebook.md` (truy vấn vi phạm, đối chứng âm, truy vấn kỳ vọng độc lập cho mỗi `INV-nn`) |
| Máy kiểm | `python scripts/check_docs.py` 0 lỗi |
| Orchestrator kiểm | Mỗi `INV-nn` đã duyệt có ≥ 1 TC và một đối chứng âm; mỗi TC có `data_layer`; test đồng thời có N định trước; test phá huỷ có người duyệt |
| Review | `reviews/review-test-impl.md` (CK-DB-01, 05, 06, 07, 16) |
| Cổng | HITL #2: QA lead duyệt TC, kế hoạch dữ liệu, N của test đồng thời; chủ dữ liệu duyệt test phá huỷ |
| Xong khi | `data-plan.md` có `Chốt HITL #2`; mọi TC có `status` = `approved` |

- Kỹ thuật: phân vùng tương đương cho kiểu dữ liệu, giá trị biên chỉ cho phân vùng có thứ tự, bảng quyết định cho điều kiện của trigger, chuyển trạng thái cho vòng đời bản ghi (thuê → trả). (Khuyến nghị; O CTFL v4.0.1 mục 4.2.1 → 4.2.4)
- Truy vấn kỳ vọng độc lập đi đường khác đối tượng đang test (bảng gốc thay view, đếm thay hàm) (DB-19).
- Đối chứng âm thử cả miền dữ liệu gốc không có (vd `quantity` > 1 với Chinook) (DB-03).

### Bước 3: script-gen-sql → luật trước lần chạy chính thức

| Trường | Nội dung |
|---|---|
| Đầu ra | `tests/test_<nhóm>.py`, SQL tham số hoá, migration của đồ án ở `db/migrations/` khi feature có migration |
| Máy kiểm | `pytest tests/unit`, `python scripts/check_sql.py`, `python scripts/check_docs.py` 0 lỗi |
| Chạy thử | `python scripts/run_tests.py <feature> --draft` (ra thư mục nháp, không ghi `run-results/`): mỗi đối chứng âm đỏ, baseline sau = trước; tối đa 2 lần mỗi TC, liệt kê trong báo cáo giao việc |
| Review | `reviews/review-script-gen.md` (CK-DB-04, 05, 08, 09, 17) |
| Cổng | Luật trước lần chạy chính thức (mục 5.2) |
| Xong khi | Luật mục 5.2 cho phép chạy chính thức |

- Fixture và test dùng lại `tests/conftest.py` của code mẫu; không tự mở kết nối superuser, không `commit()` trong test chạy trên giao dịch của fixture (DB-02, DB-16).
- Test đồng thời đặt `lock_timeout` hay `statement_timeout` ở mỗi phiên (DB-06).

### Bước 4: executor-sql

| Trường | Nội dung |
|---|---|
| Điều kiện vào | Luật mục 5.2 cho phép; `run_tests.py --official` kiểm lại ba nhãn cổng trước khi kết nối |
| Lệnh | `python scripts/run_tests.py <feature> --official` |
| Đầu ra | `run-results/run-<UTC>.json` mỗi lần (khuôn ở [tooling-database-sql.md](tooling-database-sql.md) mục 5); mục mới của `triage.md` (nhãn mục 6.1, baseline, x/N của test đồng thời) |
| Review | `reviews/review-executor.md` (CK-DB-03, 07, 18, 19) |
| Rẽ nhánh | `script-issue` → bước 5; `real-bug`, `data-issue`, `spec-gap` → HITL #3; `env-issue`, baseline lệch → tạm dừng (mục 8 của core) |
| Xong khi | Mọi TC tự động hoá có kết quả từ lần chạy chính thức hợp lệ hay lý do; mọi kết quả có nhãn |

- Lần chạy có baseline lệch không chấm test nào; xử lý nguyên nhân (dọn sai, rollback lọt, trigger ghi thừa) rồi chạy lần mới, không sửa file kết quả (DB-17).
- Test đồng thời: báo x/N, không chạy thêm để lấy lần đẹp; không gắn `flaky` (DB-06; C-49).

### Bước 5: script-gen-sql (sửa code test)

- Chỉ TC `script-issue`, tối đa 2 vòng mỗi TC; quá 2 vòng thì `needs-manual-fix`, đưa vào "Cần người dùng quyết" ([pipeline-principles-core.md](pipeline-principles-core.md) mục 12.4).
- Không đổi kỳ vọng, không bỏ đối chứng âm, không nới bất biến; thấy CSDL làm sai thì chuyển `real-bug` hay câu hỏi (C-48).

### Bước 6: bug-reporter

- Tái hiện độc lập: CSDL mới sao từ template, SQL viết tay khác code test (truy vấn khác đường, giá trị khác), ≥ 2 lần (DB-21).
- Bug ghi engine, phiên bản, SHA-256 bản chụp, mức cô lập khi liên quan, SQL tái hiện tối thiểu tham số hoá, trạng thái trước / sau vài dòng đã che (DB-12, DB-21).
- SQL tái hiện lưu ở `qa-runs/<feature>/evidence/bugs/<BUG>/repro.sql`, chạy bằng vai test trên CSDL dùng một lần. (Khuyến nghị; K ý của kit)

### Bước 7, 8, 9

- RTM bằng `python scripts/build_rtm.py <feature>` ra `rtm.md`: AC → TC → lần chạy chính thức hợp lệ mới nhất → kết quả → bug.
- TC chỉ "đạt" khi đạt ở lần chạy hợp lệ của code hiện tại và, nếu gắn `INV-nn`, đối chứng âm đã đỏ trong test đó; TC không có lần chạy hợp lệ ghi "Chưa chạy", kết quả của code cũ ghi "Hết hiệu lực"; AC chỉ đạt khi mọi TC của nó đạt (C-05, C-15; trạng thái đầy đủ ở [tooling-database-sql.md](tooling-database-sql.md) mục 4).
- Review cuối thêm họ `CK-DB`; cổng commit: không file dữ liệu tải về, kết quả đã che (DB-12).
- Hoàn tất: báo cáo mở đầu bằng bảng môi trường (engine, phiên bản, digest, bản chụp và SHA-256), bảng phủ đối tượng × loại kiểm, mục "Cải tiến trong tương lai" ghi phần chưa phủ ([template-test-completion-report-core.md](template-test-completion-report-core.md) mục 9).

## 5. Điểm duyệt của người (HITL)

### 5.1 Bảng cổng

| Điểm | Vị trí | Người quyết | Loại | Người quyết gì | Kết quả ghi vào |
|---|---|---|---|---|---|
| HITL #0 | Sau `[0a]` + review; trước mọi kết nối | Chủ hệ thống hay chủ dữ liệu | Cổng của người | Đích, bản chụp và giấy phép, dữ liệu giả, vai, người duyệt test phá huỷ | `Chốt HITL #0` ở `intake.md`; `qa-targets.json` |
| Luật đích | Mọi kết nối | orchestrator, script | Luật | Host trong danh sách, CSDL dựng lại được | Dừng; HITL #0 bổ sung |
| HITL #1 | Sau `[1]` + review | Người duyệt requirement hay chủ dữ liệu | Cổng của người | Bất biến, quy ước (NULL, làm tròn, múi giờ, collation), kỳ vọng truy vấn, câu hỏi về số bất thường | Nhãn `- **Chốt HITL #1**: <ngày>, <người duyệt>` ở `q-and-a.md` |
| HITL #2 | Sau `[2]` + review | QA lead; chủ dữ liệu cho test phá huỷ | Cổng của người | TC, kế hoạch dữ liệu, N của test đồng thời, test phá huỷ | `Chốt HITL #2` ở `data-plan.md`; `status` của `test-cases.csv` |
| Luật trước lần chạy chính thức | Sau `[3]` + review | orchestrator; `run_tests.py --official` kiểm nhãn | Luật | Còn Nghiêm trọng / Lớn thì chưa chạy; thiếu nhãn cổng thì script dừng | `reviews/review-script-gen.md` |
| HITL #3 | Sau `[4]` + review | QA lead (severity); chủ dữ liệu cho `data-issue` | Cổng của người | Bug, severity, `data-issue` (sửa dữ liệu hay chấp nhận), câu hỏi `spec-gap` | Mục "Quyết định HITL #3" của `triage.md`; câu trả lời ở `q-and-a.md` |
| Commit / push | Sau `[8]` | Chủ repo | Cổng của người | Danh sách commit; không file dữ liệu tải về, không dữ liệu thật | lịch sử git |

- Ba nhãn `Chốt HITL #0` (`intake.md`), `Chốt HITL #1` (`q-and-a.md`), `Chốt HITL #2` (`data-plan.md`) là mốc máy đọc: `run_tests.py --official` dừng khi một nhãn chưa điền ([tooling-database-sql.md](tooling-database-sql.md) mục 4) (DB-20).
- Ủy quyền cổng ghi theo bảng "Cổng ủy quyền" của `q-and-a.md` ([pipeline-principles-core.md](pipeline-principles-core.md) mục 3).

Phiếu HITL #0 của topic thêm:

```
Bản chụp: [DS-xx | bộ dữ liệu, phiên bản | URL ghim | SHA-256 | giấy phép | dữ liệu giả: có / không]
Đích: [host:cổng cục bộ | vai nạp, migration | vai test (không superuser)]
Test phá huỷ: [người duyệt | chỉ trên CSDL dùng một lần]
```

### 5.2 Luật trước lần chạy chính thức

- Như [pipeline-principles-core.md](pipeline-principles-core.md) mục 4.3, thay `qa-runs/` và lệnh chạy thử bằng `run-results/` và `--draft`; thêm: `check_sql.py` 0 lỗi, mỗi đối chứng âm đã đỏ ở lần nháp, baseline lần nháp khớp, ảnh PostgreSQL ghim digest, bản chụp khớp SHA-256.

## 6. Phân loại kết quả

### 6.1 Nhãn phân loại

| Nhãn | Nhóm chung ([pipeline-principles-core.md](pipeline-principles-core.md) mục 11) | Nghĩa | Đi tiếp |
|---|---|---|---|
| `real-bug` | Lỗi sản phẩm (ứng viên) | Đối tượng CSDL (ràng buộc, function, trigger, view, migration) vi phạm bất biến hay kỳ vọng đã duyệt | HITL #3 |
| `data-issue` | Lỗi bộ đo hoặc lỗi testware | Bản chụp vi phạm bất biến đã duyệt mà nguyên nhân là dữ liệu, không phải logic đang test; hoặc dữ liệu test do đồ án tạo sai | Bản chụp: HITL #3 (chủ dữ liệu quyết sửa dữ liệu, ghi là bug chất lượng dữ liệu hay chấp nhận); dữ liệu test: test-impl sửa `data-plan.md` |
| `script-issue` | Lỗi testware | Code test, truy vấn kiểm, fixture sai (join, đơn vị đếm, rollback lọt); đối chứng âm không đỏ | Bước 5 |
| `env-issue` | Môi trường | CSDL không sống, ảnh khác digest, bản chụp sai SHA-256, template bị giữ kết nối, baseline lệch chưa rõ nguyên nhân | Tạm dừng, dựng lại, chạy lần mới |
| `spec-gap` | Thiếu đặc tả | Quy ước làm tròn, NULL, múi giờ, collation chưa có; hành vi không có bất biến | Câu hỏi mới, HITL #3; không gọi là bug khi chưa có oracle |

- Không có nhãn `flaky`: test đồng thời báo x/N với N định trước; lỗi 1/N là ứng viên bug (C-49).
- Lỗi `40001`, `40P01` ở test đồng thời là hành vi đúng khi hệ thống chạy lại hay báo người dùng theo bất biến; nuốt lỗi là `real-bug` (DB-06).
- Kỳ vọng của test viết sai so với bất biến đã duyệt là lỗi bộ đo: về test-impl qua HITL #2 thu nhỏ ([pipeline-principles-core.md](pipeline-principles-core.md) mục 3.1), không tự sửa cho khớp kết quả (C-48).

### 6.2 Cách một lần chạy có thể báo đạt sai

Mỗi dòng là một cách lần chạy ra "đạt" mà không chứng minh gì, và máy bắt cách đó; test đơn vị của script có một ca đỏ cho mỗi dòng ([tooling-database-sql.md](tooling-database-sql.md) mục 4).

| Cách báo đạt sai | Hậu quả | Máy bắt |
|---|---|---|
| Rollback lọt: test dùng `with conn.transaction()` khi chưa có giao dịch ngoài, psycopg commit lúc ra khối (LDB-01) | Test sau đọc dữ liệu đã đổi; CSDL không còn là bản chụp | Fixture của `tests/conftest.py` dừng khi kết nối không ở trong giao dịch; `run_tests.py` so baseline sau với trước (DB-16, DB-17) |
| Template bẩn: template bị sửa hay nạp thiếu bảng nhưng psql vẫn thoát như xong (LDB-02) | Mọi lần chạy đo trên dữ liệu khác bản chụp đã ghim | `load_snapshot.py` kiểm SHA-256 và mã thoát của `psql -v ON_ERROR_STOP=1`; `run_tests.py` so baseline của CSDL mới với baseline ghi lúc nạp (DB-15) |
| Baseline lệch sau lần chạy (dọn sót, trigger ghi thừa, schema, function, view mới) | Kết quả phụ thuộc thứ tự test | `run_tests.py` so cả dấu vân tay danh mục, đánh dấu lần chạy không hợp lệ, thoát khác 0 (DB-17) |
| Oracle dùng lại câu SQL, function hay view đang test | Sai của đối tượng xuất hiện ở cả hai phía, test luôn xanh | `check_sql.py` SQL-1; fixture `q` đòi test mang `sut` gọi cả `q.sut` lẫn `q.oracle` (DB-19) |
| Truy vấn vi phạm không có đối chứng âm, hay join sai luôn trả 0 dòng | Bất biến "đạt" mà truy vấn không bắt được dòng sai nào | `neg` chạy đúng truy vấn của `casebook.md` (0 / ≥ 1 / 0 dòng); `check_sql.py` SQL-3; RTM so SHA-256 của truy vấn (DB-03) |
| Đối chứng âm tự ghi, fixture của khung bị định nghĩa lại | RTM nhận "đỏ" không do khung đo | `check_sql.py` SQL-7; plugin bỏ giá trị test tự ghi, thấy fixture lạ thì `run-error` (DB-03) |
| Một TC nhiều test, hay chạy lại cùng code tới khi đạt | Test hỏng hay lần hỏng bị che | `build_rtm.py` gộp mọi test, mọi lần chạy cùng `code_hash`, xấu nhất thắng (DB-06, DB-20) |
| Test có mật khẩu superuser trong môi trường | Test đổi template, quyền, đọc dữ liệu ngoài vai | `run_tests.py` lọc môi trường của pytest; migration qua fixture `migrate` (DB-02) |
| Test không được thu thập hay không chạy (tên file, marker lọc hết) | Ít test hơn kế hoạch mà lần chạy vẫn thoát 0 | `run_tests.py` ghi kết quả từng test; `build_rtm.py` báo TC tự động hoá không có kết quả (DB-20; C-04) |
| Baseline so giá trị sequence | Mọi lần chạy có ghi đều lệch, người đọc quen bỏ qua lệch và bỏ sót rò thật | `run_tests.py` so số dòng và mã băm nội dung mỗi bảng, bỏ sequence (DB-17) |
| Cột `last_update` đổi theo trigger sau migration bị loại âm thầm khỏi phép so | Bước xuống "trả về như cũ" trong khi dữ liệu đã khác | Test migration mẫu so dấu vân tay có và không có cột đó, luật ghi ở `data-plan.md` (DB-07) |
| `search_path` của kết nối test rỗng hay trỏ schema khác | Function của Pagila gọi tên bảng không kèm schema: lỗi `42P01`, hay đọc nhầm bảng cùng tên ở schema riêng của test | Kết nối của `tests/conftest.py` giữ `search_path` có `public` (DB-16) |
| Lần chạy chính thức khi cổng chưa chốt | Kết quả trên bất biến, TC chưa duyệt | `run_tests.py --official` dừng khi nhãn `Chốt HITL #0`, `#1`, `#2` không có dạng `YYYY-MM-DD, <người duyệt>` (DB-20) |

- Tên ca đỏ trong `tests/unit/` và câu báo của từng máy kiểm: [tooling-database-sql.md](tooling-database-sql.md) mục 4. Dòng nào chưa có ca đỏ thì qa-reviewer ghi phát hiện mức Lớn ở lượt soát bước 3.

Kết quả của một lần chạy (`run_tests.py`, ghi ở `run-<UTC>.json`; chi tiết ở [tooling-database-sql.md](tooling-database-sql.md) mục 4):

- `passed` (mã thoát 0); `failed`, `incomplete` (mã 1); sai đầu vào hay cổng chưa mở (mã 2).
- `run-error`, `invalid-dirty-template`, `invalid-leak` (mã 3): lần chạy không hợp lệ dù test có thể xanh.
- RTM chỉ tính lần chính thức hợp lệ (`passed`, `failed`, `incomplete`); mọi test của TC trong mọi lần chạy của code hiện tại, xấu nhất thắng; trạng thái TC: Passed, Failed, Lỗi chạy, Failed (xfail), Skipped, Chưa chạy, Hết hiệu lực, Chưa đủ bằng chứng (bất biến ở cột `invariant` của CSV chưa có đối chứng âm đỏ của `neg`).

## 7. Bắt đầu feature mới, đặt tên, đánh số

- Tên feature `<bộ dữ liệu>-<nhóm bảng hay luồng>` (vd `pagila-rental-payment`, `chinook-invoice`); test ở `tests/test_<nhóm>.py`.
- Feature đầu tiên của đồ án CSDL: luồng thuê và thanh toán của Pagila (`pagila-rental-payment`) kèm một migration mở rộng / thu hẹp; Chinook chỉ dùng trong test mẫu của code mẫu (quyết định chủ kit 40).
- Mã của feature: `AC-n`, `INV-nn` (bất biến), `TC-xxx`, `DS-xx` (bản chụp), `run-<UTC>` (lần chạy), cùng `Qn`, `O-xx`, `TD-xx`, `BUG-xx` như core; `Qn`, `BUG-xx` chạy tiếp số khi thêm feature.
- Requirement viết AC dạng `- **AC-n**: …` ở `qa-runs/<feature>/requirement/requirement.md`; dữ liệu mẫu không có requirement nên đồ án viết ticket mô phỏng, nguồn của bất biến là ticket và câu trả lời `Qn`.

## 8. Nơi lưu kết quả, trạng thái, chạy tiếp

### 8.1 Nơi lưu

- Tài liệu của feature ở `qa-runs/<feature>/` (`requirement/requirement.md`, `test-cases.csv`, `data-plan.md`, `casebook.md`, `q-and-a.md`, `triage.md`, `defects.md`, `rtm.md`), review ở `qa-runs/<feature>/reviews/`, kết quả lần chạy chính thức ở `run-results/`, kết quả nháp ở thư mục nháp; cây đầy đủ ở [tooling-database-sql.md](tooling-database-sql.md) mục 2.

### 8.2 Chạy tiếp

Đọc từ trên xuống, dòng đầu tiên khớp quyết định việc tiếp theo; không dòng nào bỏ qua review hay cổng.

| Có gì trong `qa-runs/<feature>/` | Nghĩa | Việc tiếp theo |
|---|---|---|
| `.qa-state.json` có `hitl_pending != null` | Chờ người duyệt | Nhắc người duyệt |
| Chưa có `intake.md` mang `Chốt HITL #0` | Chưa tiếp nhận hay chờ HITL #0 | `[0a]` |
| Có `Chốt HITL #0`, chưa có `requirement/requirement.md` | HITL #0 xong | Requirement; lần đầu: copy kit, bước 0 |
| Chỉ có requirement | Chưa bắt đầu | Bước 1 |
| `casebook.md` có bất biến, chưa có `reviews/review-test-design.md` | Bước 1 xong | Soát bước 1 |
| `q-and-a.md` chưa có `Chốt HITL #1` | Chờ HITL #1 | HITL #1 |
| Chưa có `test-cases.csv` hay `data-plan.md` | HITL #1 xong | Bước 2 |
| Có `test-cases.csv`, chưa có `reviews/review-test-impl.md` | Bước 2 xong | Soát bước 2 |
| `data-plan.md` chưa có `Chốt HITL #2` | Chờ HITL #2 | HITL #2 |
| Chưa có test của feature trong `tests/` | HITL #2 xong | Bước 3 |
| Có test, chưa có `reviews/review-script-gen.md` | Bước 3 xong | Soát bước 3, luật mục 5.2 |
| Chưa có lần chạy chính thức hợp lệ trong `run-results/` | Luật mục 5.2 đã cho | Bước 4 |
| `triage.md` có `env-issue` hay baseline lệch ở lần chạy mới nhất | Tạm dừng | Kiểm môi trường, chạy lần mới |
| `triage.md` còn `script-issue` | Vòng sửa | Bước 5 |
| Có lần chạy, chưa có `reviews/review-executor.md` | Bước 4 xong | Soát bước 4 |
| Có `real-bug`, `data-issue` hay `spec-gap` chưa có "Quyết định HITL #3" | Chờ HITL #3 | HITL #3 |
| Bug đã duyệt chưa có trong `defects.md` | HITL #3 xong | Bước 6 |
| Chưa có `rtm.md` hay `rtm.md` cũ hơn lần chạy mới nhất | Bước 6 xong | Bước 7 |
| Chưa có `reviews/review-defects.md` | Bước 7 xong | Soát bước 6 + 7 |
| Chưa có `reviews/review-final.md` | Chờ review cuối | Bước 8 |
| Review cuối đã xử lý, commit chưa duyệt | Chờ cổng commit | Trình danh sách commit |
| Commit đã duyệt | Feature hoàn tất | Feature sau hay bước 9 |

- Mốc cổng nằm trong file có commit (`intake.md`, `q-and-a.md`, `data-plan.md`, `triage.md`), nên mất `.qa-state.json` thì bảng vẫn không nhảy qua cổng.
- Bảng này là bảng chạy tiếp duy nhất của topic; lệnh điều phối trỏ tới đây.

## 9. Test lại

- Sản phẩm thật: bug `Fixed` đi luồng test lại có cổng "Test lại" (khuôn trạng thái ở [pipeline-principles-core.md](pipeline-principles-core.md) mục 7): chạy lại truy vấn vi phạm và đối chứng âm trên CSDL mới từ bản chụp đã có bản sửa, cùng test hồi quy của đối tượng liên quan; dữ liệu đã hỏng trước bản sửa có cần sửa dữ liệu không là câu hỏi riêng cho người duyệt.
- Dữ liệu mẫu không có đội sửa: bug giữ `Deferred` có quyết định của người duyệt ở HITL #3.

## 10. Hoàn tất đợt test

- Như [pipeline-principles-core.md](pipeline-principles-core.md) mục 9; báo cáo hoàn tất thêm bảng môi trường ở đầu, bảng phủ đối tượng × loại kiểm, danh sách bất biến kèm kết quả, mục "Cải tiến trong tương lai".
- Xoá CSDL dùng một lần còn sót; huỷ container và volume khi đợt xong; bộ truy vấn đối soát ở `casebook.md` giữ lại để hồi quy.

## 11. Định nghĩa xong cho một feature

**Nhóm 1 (quy trình)**:

- [ ] `qa-runs/<feature>/` đủ tài liệu của mục 4; review của mọi bước đã chạy; `check_docs.py`, `check_sql.py` 0 lỗi.
- [ ] Mọi `INV-nn` trong phạm vi có truy vấn vi phạm, truy vấn kỳ vọng độc lập và đối chứng âm đã đỏ; mọi ràng buộc trong phạm vi có TC.
- [ ] Test cô lập, migration chạy trên engine và phiên bản đích; mọi lần chạy chính thức ghi engine, phiên bản, digest, SHA-256 bản chụp.
- [ ] Mọi thao tác bị từ chối có bước đọc lại; không ghi một phần.
- [ ] Mọi lần chạy chính thức được tính có baseline sau bằng trước; số test đã chạy khớp số TC tự động hoá; RTM không còn TC "đạt" không có lần chạy hợp lệ.
- [ ] Test đồng thời báo x/N với N đã duyệt; dòng sót 0; quét riêng tư sạch; cổng ủy quyền (nếu có) đã có ngày xác nhận.

**Nhóm 2 (sẵn sàng phát hành, chỉ với sản phẩm thật)**: không còn vi phạm bất biến liên quan tiền hay mất dữ liệu; migration có kế hoạch quay lui đã thử; không còn bug High trở lên đang mở trừ chấp nhận rủi ro ghi rõ.

## 12. CI

- CI của code mẫu dựng PostgreSQL làm service container trên runner Linux (ảnh ghim digest), nạp bản chụp, chạy `pytest tests/unit`, `check_sql.py`, `check_docs.py` và test mẫu; CSDL là của chính đồ án, không phải hệ thống của người khác.
- Ảnh trong ví dụ của tài liệu GitHub không ghim phiên bản; workflow của code mẫu ghim digest ([tooling-database-sql.md](tooling-database-sql.md) mục 3). (Khuyến nghị; O GitHub Docs PostgreSQL service containers)

## Nguồn

- Khung pipeline: [pipeline-principles-core.md](pipeline-principles-core.md) mục 3, 10, 11, 12; thứ tự mục theo topic `performance-k6` của kit.
- Bước, cổng, sơ đồ bắt buộc, nhãn phân loại: hướng dẫn PM v0.2 mục 2.3 (e) → (j); hướng dẫn QA v0.2 mục 5.1, 5.2, 5.6, 5.7 (bản lưu ở `reviews/`, chỉ ở kit).
- Quyết định chủ kit 27 (PostgreSQL + pytest + Chinook, thêm Pagila), 36 (giảm trước điểm yếu), 40 (feature đầu tiên), 41 (topic tự đủ), 42 (CI chạy test thật).
- Template database, giao dịch, khoá, mã lỗi, `EXPLAIN`, psycopg, pytest, CTFL v4.0.1, GitHub Actions: nguồn O đọc 2026-12-23 ([sources-core.md](sources-core.md) mục 2.13).
- Thời gian nạp và sao, bẫy `transaction()`, trigger `last_updated` sau backfill, `search_path`, quyền của vai test, mục 6.2: lần thử môi trường của topic 2026-12-23 (K, ý của kit).
