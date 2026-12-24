# Kiểm thử cơ sở dữ liệu luồng thuê và thanh toán Pagila (PostgreSQL, pytest)

Đồ án kiểm thử cơ sở dữ liệu quan hệ một luồng nghiệp vụ, thuê đĩa và thanh toán của bộ dữ liệu mẫu Pagila nạp vào PostgreSQL cục bộ, bằng SQL, pytest và psycopg, dựng từ mẫu qa-agent-kit topic `database-sql`.

- **Hệ thống được test**: Pagila (commit `6ea53f8`, từ bản `pagila-v4.1.2`) trên PostgreSQL 18.7 kèm pgvector, chạy cục bộ bằng Docker
- **Phạm vi**: `rental`, `inventory`, `payment` (55 phân vùng), `film_in_stock`, `inventory_held_by_customer`, trigger `last_updated`, migration mở rộng / thu hẹp của đồ án (hạn trả `due_date`)
- **Kết quả**: một lần chạy chính thức hợp lệ, 25 TC (29 test): 21 đạt, 8 đỏ; 6/11 AC đạt; 4 bug sản phẩm High (ràng buộc thiếu, phân vùng hết hạn) và 3 bug chất lượng dữ liệu của bản chụp (1 Critical), so với requirement mô phỏng
- **Công cụ**: Python 3.12, pytest 9.2.0, psycopg 3.3.10, Docker Compose
- **Phiên bản kit**: qa-agent-kit v0.2.0-dev+37c4203 (nhãn do `kickoff-copy.mjs` in khi dựng đồ án), bản trước khi đưa bài học của đồ án này về kit
- **Cập nhật**: 2026-12-23

## Summary (English)

- **System under test**: Pagila (commit `6ea53f8`, from `pagila-v4.1.2`) on PostgreSQL 18.7 with pgvector, run locally with Docker
- **Scope**: rental and payment flow: `rental`, `inventory`, `payment` (55 partitions), `film_in_stock`, `inventory_held_by_customer`, the `last_updated` trigger, and the project's expand / contract migration (due date `due_date`)
- **Outcome**: one valid official run, 25 TC (29 tests): 21 passed, 8 red; 6/11 AC met; 4 High product bugs (missing constraints, expired partitions) and 3 data-quality bugs in the snapshot (1 Critical), measured against a simulated requirement
- **Approach**: SQL, pytest and psycopg; every invariant has a negative control that must turn red; a run leaves no trace (row counts and content hashes compared before and after); the official run passes a gate (approval labels, committed files, pinned digest); CI repeats a draft run that must reproduce the official run test by test
- **How to run**: sections [Thử nhanh bằng Docker](#thử-nhanh-bằng-docker) and [Cách chạy chính thức](#cách-chạy-chính-thức) (in Vietnamese)
- **Documents**: [test completion report](docs/test-completion-report-20261223.md), [test plan](docs/ke-hoach-kiem-thu.md), [bug reports](qa-runs/pagila-rental-payment/defects.md), [traceability matrix](qa-runs/pagila-rental-payment/rtm.md)

## Tóm tắt

Đồ án chạy trọn quy trình kiểm thử CSDL trên một luồng: tiếp nhận, khám phá chỉ đọc, câu hỏi requirement, bất biến có nguồn, test case, kế hoạch dữ liệu ba lớp, test pytest có đối chứng âm, một lần chạy chính thức có dấu vân tay môi trường, phân loại, bug report kèm SQL tái hiện, RTM sinh bằng script và báo cáo hoàn tất.

Pagila không có đặc tả nghiệp vụ. Đồ án viết một ticket mô phỏng (AC-1 → AC-11); vai PM trả lời 23 câu hỏi, mỗi câu trả lời là giả định ghi rõ. Số bất thường trên dữ liệu mẫu (vd 14 665 thanh toán sớm hơn ngày thuê) là quan sát và câu hỏi, không phải oracle. "Bug" ở đây là lệch so với ticket mô phỏng, không phải lỗi được tác giả Pagila công nhận.

## Hệ thống được test

- **Pagila**: bộ dữ liệu mẫu một chuỗi cửa hàng cho thuê đĩa, bản chuyển sang PostgreSQL của Sakila.
- **Bản công khai để tham khảo**: repo https://github.com/devrimgunduz/pagila (PostgreSQL License).
- **Nơi chạy test**: PostgreSQL 18.7 trong Docker trên máy, `127.0.0.1:55432`; ảnh ghim digest; hai file SQL tải theo URL ghim commit, kiểm SHA-256, nạp vào một template khoá kết nối.

| | Bản công khai | Bản chạy test |
|---|---|---|
| Là gì | Hai file SQL trong repo Pagila | CSDL nạp từ hai file đó, template khoá kết nối |
| Phiên bản | Nhánh chính đổi theo thời gian | Commit ghim, SHA-256 `071ee940…`, `a88efa94…` |
| Vai trò | Để người đọc tìm hiểu, tự dựng | Mỗi lần chạy sao một CSDL dùng một lần |

Dữ liệu tải về không commit; lệnh ghi, migration, `DROP DATABASE` chỉ chạy trên bản sao dùng một lần của chính đồ án. Chi tiết: `docs/he-thong-duoc-test.md`.

## Kết quả

Lần chạy chính thức `run-20261223T114604Z` (commit `fad9a28`), 2026-12-23; RTM: `qa-runs/pagila-rental-payment/rtm.md`.

| AC | Nội dung | Kết quả |
|---|---|---|
| AC-1, AC-2 | `film_in_stock`, `inventory_held_by_customer` khớp truy vấn độc lập, theo vòng đời lượt thuê | Đạt |
| AC-3 | Một bản đĩa ở tay tối đa một khách | **Không đạt**: lượt mở thứ hai được ghi (BUG-01), hai phiên đồng thời 0/20; bản chụp có 2 908 cặp chồng (BUG-05) |
| AC-4 | Trigger `last_updated`, bảng quyết định 7 luật | Đạt |
| AC-5 | Thanh toán ghi được tới ngày hiện tại | **Không đạt**: không có phân vùng từ 2026-08-01, `now()` bị từ chối (BUG-03) |
| AC-6 | Số tiền không âm, tối đa 999,99, làm tròn | **Không đạt**: -0,01 được ghi (BUG-04) |
| AC-7 | Thanh toán không mồ côi ở mọi phân vùng | **Không đạt**: 49/55 phân vùng thiếu khoá ngoại (BUG-02) |
| AC-8 | Thanh toán đúng khách, không sớm hơn ngày thuê | **Không đạt** do dữ liệu: 5 sai khách (BUG-06), 14 665 sớm (BUG-07) |
| AC-9, AC-10 | Thuê và trả tiền một giao dịch; vai ứng dụng không `TRUNCATE`, `ALTER` | Đạt (AC-9: TC-020 kiểm hành vi giao dịch của engine, Pagila không có function thuê) |
| AC-11 | Migration hạn trả: lên, xuống, lên từng pha; code ghi cũ; `lock_timeout` | Đạt |

| Đồng thời (N = 20, định trước) | Kết quả |
|---|---|
| Hai phiên kiểm rồi thuê cùng bản đĩa, READ COMMITTED | 0/20 đúng một lượt mở (BUG-01) |
| Cùng kịch bản, SERIALIZABLE | 20/20 phiên sau nhận `40001` |
| Hai phiên cùng ghi trả một lượt thuê | 20/20 đúng một phiên ghi |

- Mọi bug `Deferred`: dữ liệu mẫu không có đội sửa; test của bug giữ đỏ.
- **Căn cứ**: 4 bug sản phẩm dựa trên câu trả lời Q1, Q8, Q11, Q12 của vai PM theo ủy quyền; sáu câu then chốt được project-manager, qa-reviewer xác nhận sau đợt theo giao việc của chủ đồ án (2026-12-23), không câu nào đổi; tiêu chí kết thúc nhóm 1 đạt 6/6, đợt đóng.
- Các quyết định ở cổng HITL #0 → #3 do orchestrator đưa ra theo ủy quyền của chủ đồ án; project-manager và qa-reviewer xem lại; sáu câu trả lời có ảnh hưởng lớn đã xác nhận (`qa-runs/pagila-rental-payment/q-and-a.md` mục "Căn cứ xác nhận", báo cáo mục 6).

Chi tiết: `docs/test-completion-report-20261223.md`; `qa-runs/pagila-rental-payment/triage.md`, `defects.md`.

## Vì sao kết quả không thể xanh giả

Một lần pytest thoát 0 chưa phải là "đạt". Đồ án chặn các cách xanh giả đã biết (`docs/qa-kit/pipeline-database-sql.md` mục 6.2) bằng năm lớp, đều do máy kiểm; giới hạn còn lại: oracle là ticket mô phỏng, và vài biên lấy từ schema (`docs/ke-hoach-kiem-thu.md` mục 2.1).

1. **Oracle phải đỏ được**: mỗi bất biến `INV-nn` có truy vấn vi phạm ở `casebook.md`; fixture `neg` đọc đúng truy vấn đó (test không tự viết lại), chạy trên dữ liệu (0 dòng), sau câu phá trong savepoint (≥ 1 dòng), sau rollback (0 dòng). `build_rtm.py` chỉ cho TC có bất biến là "Passed" khi có bản ghi đỏ của `neg` với SHA-256 khớp `casebook.md`. Bản chụp đã vi phạm bất biến thì đối chứng âm chạy trên dữ liệu sửa tạm trong savepoint, rồi kiểm dữ liệu gốc.
2. **Oracle độc lập với đối tượng**: `q.sut` chạy function đang test, `q.oracle` chạy truy vấn trên bảng gốc; oracle gọi lại đối tượng hay lặp SQL của nó thì lỗi (`check_sql.py` SQL-1, gác lúc chạy). Một test so hai truy vấn kỳ vọng với `casebook.md`.
3. **Lần chạy không để lại dấu**: test chạy trong giao dịch ngoài rollback hay trên CSDL dùng một lần; `run_tests.py` so số dòng, băm nội dung mỗi bảng và dấu vân tay danh mục trước và sau; lệch thì lần chạy không hợp lệ, không chấm test nào. Test chạy bằng vai không superuser, không có mật khẩu quản trị.
4. **Lần chính thức qua cổng**: `run_tests.py --official` từ chối khi thiếu nhãn `Chốt HITL #0`, `#1`, `#2`, khi file quyết định lần chạy chưa commit, khi container khác digest; ghi commit, `code_hash`, digest, SHA-256, baseline, x/N. RTM chỉ tính lần chính thức hợp lệ của code hiện tại, mọi lần cùng code đều tính, xấu nhất thắng.
5. **CI không nới test**: CI chạy lần nháp trên PostgreSQL của chính nó và đòi lần nháp tái hiện lần chính thức từng test: cùng kết cục, cùng chỗ hỏng, còn đủ đối chứng âm (`scripts/compare_draft.py`); test mới đỏ hay bug tự hết đều làm CI đỏ.

## Agent và cổng duyệt

Sơ đồ cho thấy agent của từng bước, file chính mỗi agent ghi, cổng của người và vòng soát của qa-reviewer. Hình khối: chữ nhật = orchestrator, agent theo bước; bo tròn = qa-reviewer; hình thoi = cổng của người; lục giác = luật do orchestrator, script áp; hình bình hành = file.

```mermaid
flowchart TD
    OR["orchestrator<br/>/qa-orchestrator"]
    S0A["[0a] intake"]
    F0[/"intake.md, q-and-a.md"/]
    H0{"HITL #0<br/>đích, bản chụp, vai"}
    S1["[1] test-design<br/>explore.py chỉ đọc"]
    F1[/"spec-review.md O-01 → O-13,<br/>Q1 → Q23, INV-01 → INV-06"/]
    H1{"HITL #1<br/>bất biến, câu trả lời"}
    S2["[2] test-impl"]
    F2[/"test-cases.csv TC-001 → 025,<br/>data-plan.md, casebook.md"/]
    H2{"HITL #2<br/>TC, test phá huỷ, N = 20"}
    S3["[3] script-gen-sql<br/>nháp, đối chứng âm đỏ"]
    F3[/"tests/test_*.py,<br/>db/migrations/001, 002"/]
    GD{{"Luật trước lần chạy<br/>check_sql, nhãn cổng, commit"}}
    S4["[4] executor-sql<br/>CSDL mới, baseline"]
    FR[/"run-results/, triage.md"/]
    H3{"HITL #3<br/>bug, data-issue"}
    S6["[6] bug-reporter<br/>repro.sql ×2"]
    F7[/"defects.md, rtm.md<br/>build_rtm.py"/]
    QR(["qa-reviewer<br/>sau mỗi bước, [8]"])
    HC{"Commit, push"}
    OR -- "gọi theo bước" --> S0A
    S0A --> F0 --> H0 --> S1 --> F1 --> H1 --> S2 --> F2 --> H2 --> S3 --> F3 --> GD --> S4 --> FR
    FR -- "real-bug, data-issue" --> H3 --> S6 --> F7
    OR -- "gọi soát đầu ra" --> QR
    F7 -- "[8] review cuối" --> QR
    QR -- "review-final.md" --> HC

    classDef agent fill:#E1F5EE,stroke:#1D9E75,color:#1b1b1b
    classDef review fill:#E8E6FA,stroke:#6a5fc9,color:#1b1b1b
    classDef human fill:#FAEEDA,stroke:#BA7517,color:#1b1b1b
    classDef file fill:#FAECE7,stroke:#D85A30,color:#1b1b1b
    class OR,S0A,S1,S2,S3,GD,S4,S6 agent
    class QR review
    class H0,H1,H2,H3,HC human
    class F0,F1,F2,F3,FR,F7 file
```

Đọc sơ đồ:

- Đợt này chủ đồ án ủy quyền HITL #0 → #3 cho orchestrator; mỗi quyết định ghi ở bảng "Cổng ủy quyền" của `qa-runs/pagila-rental-payment/q-and-a.md`, project-manager và qa-reviewer xem lại và, theo giao việc của chủ đồ án, xác nhận sau đợt (2026-12-23).
- qa-reviewer và project-manager chạy là agent con độc lập, ngữ cảnh tách khỏi orchestrator; biên bản ở `qa-runs/pagila-rental-payment/reviews/`, `reviews/`.
- Pipeline đầy đủ: `docs/qa-kit/pipeline-database-sql.md`.

## Cấu trúc vận hành

Sơ đồ cho thấy những gì chạy trên máy và trên CI trong một lần chạy. Hình khối: hình thoi = người; chữ nhật = phiên AI, script, container; lục giác = máy kiểm (cho qua hay chặn); bo tròn = kiểm tra trên CI; hình bình hành = file, CSDL.

```mermaid
flowchart LR
    NG{"Người duyệt<br/>cổng, commit"}
    subgraph MAY["Máy chạy test"]
        AI["Phiên Claude Code<br/>orchestrator, agent"]
        subgraph REPO["Repo đồ án"]
            LS["load_snapshot.py<br/>SHA-256, ON_ERROR_STOP"]
            RT["run_tests.py<br/>--draft / --official"]
            RTM["build_rtm.py"]
            GK{{"qa-targets.json, nhãn cổng,<br/>check_sql, baseline"}}
            OUT[/"run-results/, rtm.md"/]
        end
        subgraph DK["Docker"]
            PG["PostgreSQL 18.7 + pgvector<br/>ghim digest, 127.0.0.1:55432"]
            TPL[/"template pagila<br/>khoá kết nối"/]
            CL[/"CSDL dùng một lần<br/>vai qa_test"/]
        end
    end
    subgraph CI["CI"]
        CK(["checks.yml: PostgreSQL service,<br/>test đơn vị, nháp so chính thức, RTM"])
        GL(["gitleaks.yml: lịch sử, cây thư mục"])
    end
    NG -- "duyệt" --> AI
    AI --> LS
    AI --> RT
    AI --> RTM
    LS -- "vai postgres: nạp" --> TPL
    RT -- "kiểm trước khi kết nối" --> GK
    GK -- "đạt: CREATE DATABASE … TEMPLATE" --> CL
    PG --- TPL
    TPL --> CL
    RT -- "run-UTC.json" --> OUT
    RTM -- "đọc run-results/" --> OUT
    CK -. "CSDL của chính CI, không tới máy khác" .-> OUT

    classDef agent fill:#E1F5EE,stroke:#1D9E75,color:#1b1b1b
    classDef review fill:#E8E6FA,stroke:#6a5fc9,color:#1b1b1b
    classDef human fill:#FAEEDA,stroke:#BA7517,color:#1b1b1b
    classDef file fill:#FAECE7,stroke:#D85A30,color:#1b1b1b
    class AI,LS,RT,RTM,GK,PG agent
    class CK,GL review
    class NG human
    class OUT,TPL,CL file
```

Đọc sơ đồ:

- `run_tests.py` không đạt điều kiện (host ngoài `qa-targets.json`, nhãn cổng chưa điền, file chưa commit, digest khác) thì không kết nối CSDL.
- Test cần commit (đồng thời, migration) dùng CSDL dùng một lần riêng; migration chạy bằng vai chủ đối tượng qua `run_tests.py`, pytest không có mật khẩu vai đó.
- CI dựng PostgreSQL của chính nó cùng digest, nạp bản chụp theo URL ghim, chạy lần nháp; CI không chạy lần chính thức (không có cổng người duyệt).

## Bảng kiểm chứng

| Lệnh | Lần chạy gần nhất | Kết quả | Không chứng minh |
|---|---|---|---|
| `python db/load_snapshot.py` | 2026-12-23 | Pagila 16 bảng, 122 209 dòng, Chinook 11 bảng, 15 607 dòng, khớp bản ghim | Dữ liệu đúng nghiệp vụ (chỉ đúng bản ghim) |
| `QA_REQUIRE_DB=1 python -m pytest tests/unit` | 2026-12-23 | 173 passed (gác false-green, máy kiểm, `compare_draft.py`) | Hành vi của Pagila |
| `python scripts/check_sql.py`, `check_docs.py` | 2026-12-23 | 0 lỗi | Nội dung tài liệu đúng |
| `python scripts/check_target.py postgresql://10.0.0.5:5432` | 2026-12-23 | Từ chối, mã thoát 1 | Mạng ngoài script |
| `python scripts/run_tests.py pagila-rental-payment --official` | 2026-12-23 | `failed`, hợp lệ: 21/29 test đạt, baseline sau = trước | Hành vi trên engine, dữ liệu khác |
| `python scripts/compare_draft.py pagila-rental-payment` | 2026-12-23 | Lần nháp khớp lần chính thức từng test | Lỗi khác trong cùng một `assert` (giới hạn ở kế hoạch 5.3) |
| `repro.sql` của BUG-01 → BUG-07 | 2026-12-23 | Mỗi bug tái hiện 2/2 lần trên CSDL mới | Bug trên dữ liệu thật |
| CI `checks.yml`, `gitleaks.yml` | 2026-12-23, commit `bc2f705` | Xanh lần đầu: nạp khớp bản ghim, 173 test đơn vị, nháp `example` 6/6, nháp feature khớp lần chính thức từng test, RTM khớp; Gitleaks không phát hiện | Môi trường khác Ubuntu |

## Thử nhanh bằng Docker

Cần Docker, Python 3.12; các lệnh chỉ chạm container cục bộ. Mật khẩu là giá trị tự chọn, gõ ở dòng lệnh.

```bash
export QA_DB_ADMIN_PASSWORD=<tự chọn> QA_DB_TEST_PASSWORD=<tự chọn>
python -m venv .venv && source .venv/bin/activate   # Windows: source .venv/Scripts/activate
python -m pip install --require-hashes -r requirements-lock.txt
docker --context default compose up -d --wait        # PostgreSQL 18.7, cổng 127.0.0.1:55432
python db/load_snapshot.py                           # tải Pagila, Chinook theo URL ghim, kiểm SHA-256
python scripts/run_tests.py pagila-rental-payment --draft   # ra test-results/, không vào qa-runs/
python scripts/compare_draft.py pagila-rental-payment       # so với lần chính thức đã commit
docker --context default compose down -v --remove-orphans
```

## Cách chạy chính thức

```bash
QA_REQUIRE_DB=1 python -m pytest tests/unit && python scripts/check_sql.py && python scripts/check_docs.py
python scripts/run_tests.py pagila-rental-payment --official
python scripts/build_rtm.py pagila-rental-payment
```

- Lần chính thức cần nhãn `Chốt HITL #0` (`intake.md`), `#1` (`q-and-a.md`), `#2` (`data-plan.md`) dạng `YYYY-MM-DD, <người duyệt>` và file quyết định lần chạy đã commit; kết quả ghi vào `qa-runs/pagila-rental-payment/run-results/`.

### Kiểm tra tự động (CI)

- `.github/workflows/checks.yml` chạy ở mỗi push lên `main` và pull request: PostgreSQL service ghim digest, mật khẩu ngẫu nhiên che trong log, nạp bản chụp, test đơn vị có gác CSDL, `check_sql`, `check_docs`, lần nháp mọi feature so với lần chính thức, `rtm.md` sinh lại khớp bản commit.
- `.github/workflows/gitleaks.yml`: Gitleaks 8.30.1 (ảnh ghim digest) quét lịch sử git và cây thư mục.

## Bản đồ repo

| Đường dẫn | Nội dung |
|---|---|
| `docs/he-thong-duoc-test.md` | Bộ dữ liệu, nguồn, dựng và dựng lại, vai, giấy phép |
| `docs/ke-hoach-kiem-thu.md` | Kế hoạch kiểm thử: rủi ro, nguồn gốc quy tắc, tiêu chí, CI |
| `docs/test-completion-report-20261223.md` | Báo cáo hoàn tất: môi trường, phủ, kết quả, bug, sai lệch, cải tiến |
| `docs/ai-log.md` | Nhật ký dùng AI |
| `docs/qa-kit/` | Tài liệu của qa-agent-kit: luật, pipeline, mẫu, bài học |
| `qa-runs/pagila-rental-payment/intake.md`, `q-and-a.md` | Tiếp nhận; câu hỏi, câu trả lời, bảng "Cổng ủy quyền" |
| `qa-runs/pagila-rental-payment/requirement/`, `spec-review.md`, `viewpoint.csv` | Ticket mô phỏng; đối tượng, quan sát, bảng phủ |
| `qa-runs/pagila-rental-payment/casebook.md`, `test-cases.csv`, `data-plan.md` | Bất biến và truy vấn; test case; kế hoạch dữ liệu |
| `qa-runs/pagila-rental-payment/run-results/`, `triage.md`, `defects.md`, `evidence/`, `rtm.md` | Lần chính thức; phân loại; bug và SQL tái hiện; RTM |
| `qa-runs/pagila-rental-payment/reviews/`, `reviews/` | Biên bản review từng bước, PM |
| `db/`, `scripts/`, `tests/` | Bản chụp, nạp, migration; script chạy, máy kiểm; test và test đơn vị |
| `qa-runs/example/`, `tests/test_*_example.py` | Bộ mẫu của code mẫu (smoke của bước 0, dữ liệu test đơn vị) |

## Giấy phép

Pagila phát hành theo PostgreSQL License; PostgreSQL và pgvector theo PostgreSQL License; Chinook (chỉ ở test mẫu) theo MIT. Repo này không chứa file dữ liệu hay ảnh Docker của các dự án đó; người chạy tải dữ liệu theo URL ghim và kéo ảnh theo digest.

## Lịch sử thay đổi

| Ngày | Thay đổi |
|---|---|
| 2026-12-23 | Tạo README của đồ án |
| 2026-12-23 | Kết quả: cổng ủy quyền và sáu câu then chốt đã xác nhận, nhóm 1 đạt 6/6 |
| 2026-12-24 | Thêm mục Summary (English) |
