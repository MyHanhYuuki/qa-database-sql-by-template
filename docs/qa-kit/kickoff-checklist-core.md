# Danh sách kiểm mở và đóng đồ án (kickoff-checklist-core)

Danh sách việc phải xong khi mở một đồ án test từ kit và khi đóng đồ án, mỗi việc một mã `CK-KICKOFF-nn` hoặc `CK-CLOSE-nn`.

- **Dùng khi**: người dùng đưa yêu cầu test và mở đồ án (mục 1–6), đóng đồ án hoặc kết thúc đợt test (mục 7)
- **Người làm**: AI mở đồ án làm; người dùng duyệt mục ghi "người duyệt"
- **Mã**: `CK-KICKOFF-01` → `21`, `CK-CLOSE-01` → `08`

## Quy ước

- Mỗi việc có cột **Hiệu lực**: Bắt buộc hoặc Khuyến nghị ([doc-standard-core.md](doc-standard-core.md) mục 8). Việc Khuyến nghị bỏ qua thì ghi lý do ở `docs/ai-log.md`.
- `<topic>` là tên topic đã chọn (vd `web-api-playwright`); `<feature>` là tên chức năng theo quy ước của `pipeline-<topic>.md`.
- Thứ tự đọc tài liệu sau khi copy ghi ở khung `CLAUDE.md` (mục 4).

## Luồng mở đồ án

Sơ đồ cho thấy các bước mở một đồ án từ lời yêu cầu test tới khi chạy feature đầu tiên. Hình khối: chữ nhật = việc của AI, lục giác = rẽ nhánh do AI, bo tròn = máy kiểm, hình thoi = người, hình bình hành = file.

```mermaid
flowchart TD
    RQ{"Người dùng<br/>test màn hình X"}
    IN["[0a] intake<br/>intake.md, chọn topic"]
    ST{{"Có topic cho<br/>kiểu test này?"}}
    NT[/"Báo người dùng:<br/>viết topic mới trước"/]
    H0{"HITL #0<br/>phạm vi, đích được phép"}
    CP["Copy kit vào đồ án<br/>ghép tools: của topic"]
    MK(["Kiểm bản copy<br/>file, link"])
    SE[/"setup-env-topic.md<br/>điền từ intake.md"/]
    B0["Bước 0: dựng dự án<br/>smoke fail được, CI xanh"]
    CL[/"CLAUDE.md<br/>docs/ai-log.md mục đầu"/]
    TP[/"Kế hoạch test<br/>template-test-plan-core.md"/]
    F1["/qa-orchestrator<br/>feature đầu tiên, bước 1"]
    HP{"HITL #1<br/>kèm duyệt kế hoạch"}
    F2["Bước 2 trở đi"]
    RQ --> IN
    IN --> ST
    ST -- "không" --> NT
    ST -- "có" --> H0
    H0 -- "cần sửa" --> IN
    H0 -- "duyệt" --> CP
    CP --> MK
    MK --> SE
    SE --> B0
    B0 --> CL
    CL --> TP
    TP --> F1
    F1 --> HP
    HP -- "cần sửa kế hoạch" --> TP
    HP -- "duyệt" --> F2

    classDef agent fill:#E1F5EE,stroke:#1D9E75,color:#1b1b1b
    classDef review fill:#E8E6FA,stroke:#6a5fc9,color:#1b1b1b
    classDef human fill:#FAEEDA,stroke:#BA7517,color:#1b1b1b
    classDef file fill:#FAECE7,stroke:#D85A30,color:#1b1b1b
    class IN,ST,CP,B0,F1,F2 agent
    class MK review
    class RQ,H0,HP human
    class NT,SE,CL,TP file
```

Đọc sơ đồ:

- Tiếp nhận chạy trước mọi request tới hệ thống; không có topic phù hợp thì dừng ngay, không tự chế pipeline.
- Copy kit và bước 0 chỉ sau khi HITL #0 duyệt; luật của cổng ở [pipeline-principles-core.md](pipeline-principles-core.md) mục 3.2.
- Bước 0 làm một lần cho cả repo, trước mọi feature.
- Kế hoạch test được người duyệt chốt ở phiếu HITL #1 của feature đầu tiên (mục bắt buộc của phiếu, không thêm cổng), trước khi thiết kế test case; đồ án mẫu viết kế hoạch sau khi đã test (hồi cứu), đó là thiếu sót quy trình đã ghi nhận.

## 1. Trước khi copy

| Mã | Việc | Xong khi | Hiệu lực |
|---|---|---|---|
| CK-KICKOFF-18 | Người dùng đưa yêu cầu test: chạy tiếp nhận `[0a]` trước mọi request tới hệ thống, ghi `intake.md` theo [template-intake-core.md](template-intake-core.md), câu hỏi vào `q-and-a.md` mục "Tiếp nhận" | Mọi ô của `intake.md` có nguồn hoặc nhãn `Giả định` / `Thiếu`; qa-reviewer đã soát | Bắt buộc |
| CK-KICKOFF-01 | Chọn topic theo kiểu test người dùng cần, lấy từ ô "Topic" của `intake.md` (bảng dưới). Kiểu test chưa có topic: không tự chế pipeline, báo người dùng, đề xuất viết topic mới trước | Topic ghi được vào nhãn đầu `CLAUDE.md` | Bắt buộc |
| CK-KICKOFF-19 | Người duyệt duyệt HITL #0: phạm vi, danh sách đích được phép, quyền test, câu hỏi blocking; RoE, cho phép tải khi topic cần ([pipeline-principles-core.md](pipeline-principles-core.md) mục 3.2) | `intake.md` có dòng `Chốt HITL #0` | Bắt buộc |
| CK-KICKOFF-20 | Danh sách đích được phép (allowlist, mỗi dòng `scheme://host:cổng`) chép vào phiếu setup-env và file danh sách đích có commit của topic; production mặc định không, bên thứ ba không; có cách chặn đích ngoài danh sách theo topic (C-47) | Ô danh sách đích của phiếu có giá trị; lần chạy thử tới đích ngoài danh sách (cổng khác, host khác) bị chặn | Bắt buộc |
| CK-KICKOFF-02 | Phiếu `setup-env-<topic>.md` điền trước từ mục "Nháp setup-env" của `intake.md`; ô còn trống thì hỏi người dùng, gom một lần (C-19). Điền ngay ở bản copy trong `docs/qa-kit/`; hệ thống mẫu của topic thì chép cột ví dụ rồi sửa ô khác (Khuyến nghị; H bài học 11) | Mọi ô Bắt buộc của phiếu có giá trị | Bắt buộc |
| CK-KICKOFF-03 | Mật khẩu, token chỉ để trong biến môi trường (`.env`), không ghi vào file nào (C-39); `.env` chỉ cho bí mật và không bắt buộc: chưa có thì test cần mật khẩu bỏ qua kèm lý do, smoke vẫn chạy | `.env` có trong `.gitignore`; phiếu chỉ ghi tên biến | Bắt buộc |
| CK-KICKOFF-04 | Hệ thống của công ty: repo đích **private**, không gửi dữ liệu thật ra dịch vụ ngoài (C-41) | Người dùng xác nhận loại repo | Bắt buộc |
| CK-KICKOFF-05 | Xác định người duyệt ở các cổng HITL và người quyết priority (PO thật hay giả định) | Tên / vai ghi trong phiếu setup-env | Bắt buộc |
| CK-KICKOFF-06 | Xác định hệ thống test là dùng chung hay riêng; dùng chung thì đặt ngân sách request | Ô tương ứng của phiếu setup-env có giá trị | Bắt buộc |

| Người dùng muốn test | Topic |
|---|---|
| Web (màn hình, luồng người dùng), REST API bằng Playwright | `web-api-playwright` (có sẵn) |
| Bảo mật web và API, hiệu năng, cơ sở dữ liệu, ứng dụng di động, chatbot dùng LLM | dự kiến: `security-web-api`, `performance-k6`, `database-sql`, `mobile-appium`, `ai-chatbot-llm` (chưa có, viết topic trước) |

## 2. Copy xong thì kiểm

Đồ án phải **tự chứa đủ**: sau khi copy, đồ án không trỏ ngược về kit. Bảng dưới là bảng copy duy nhất; `AGENTS.md` của kit chép nguyên bảng này và máy kiểm của kit so hai bảng (K17, chỉ ở kit).

| Từ kit | Tới đồ án |
|---|---|
| `agents/<tên>.md`: agent `intake` (mọi topic) và agent của topic theo nhãn **Agent tham gia** của `pipeline-<topic>.md` (danh sách của từng topic chỉ ở nhãn đó; `kickoff-copy.mjs` in số agent đã copy) | `.claude/agents/<tên>.md`; dòng `tools:` của agent chung ghép công cụ của topic theo `mcp-<topic>.md` mục 3 (hoặc `tooling-<topic>.md` mục 7) (CK-KICKOFF-21) |
| `agents/README.md` | `docs/qa-kit/readme-agents.md` |
| `commands/qa-orchestrator-<topic>.md` (lệnh điều phối của topic; orchestrator là lệnh `/qa-orchestrator`, không phải file agent) | `.claude/commands/qa-orchestrator.md` (đổi tên khi copy; người dùng vẫn gõ `/qa-orchestrator`) |
| `commands/README.md` | `docs/qa-kit/readme-commands.md` |
| `core/*.md` (trừ `README.md`, `template-qa-kit-map-core.md`) | `docs/qa-kit/` (giữ nguyên tên file) |
| `core/README.md` | `docs/qa-kit/readme-core.md` |
| `core/template-qa-kit-map-core.md` | `docs/qa-kit/README.md`: chỉ lấy phần trong khối khung, thay mọi `<…>`; bỏ phần "Cách dùng", "Nguồn" của file mẫu, không giữ tên mẫu |
| `topics/<topic>/*.md` (trừ `README.md`; gồm `checklist-<topic>.md`) | `docs/qa-kit/` (giữ nguyên tên file) |
| `topics/<topic>/README.md` | `docs/qa-kit/readme-<topic>.md` |
| `topics/<topic>/starter/README.md` | `docs/qa-kit/readme-starter-<topic>.md` |
| `topics/<topic>/starter/` (trừ `README.md`) | gốc repo đồ án, copy nguyên cả cây thư mục, gồm thư mục con và file ẩn (`.gitignore`); chỉnh ở bước 0 (CK-KICKOFF-11) theo `tooling-<topic>.md` mục "Code mẫu: việc cần chỉnh" |
| Chỉ khi `pipeline-<topic>.md` có nhãn **Topic nền**: `topics/<topic nền>/*.md` (trừ `pipeline-`, `setup-env-`, `example-`, `README.md`) | `docs/qa-kit/` (giữ nguyên tên file) |
| Chỉ khi có **Topic nền**: `topics/<topic nền>/starter/` (trừ `README.md`) | gốc repo đồ án, copy trước code mẫu của topic; code mẫu của topic chép đè, file trùng tên ghi ở `tooling-<topic>.md` mục 6 |
| `topics/README.md`, `tools/`, `reviews/`, file ở gốc kit | không copy (chỉ dùng ở repo kit) |

- README của thư mục đổi tên khi copy để không trùng nhau và không bị hiểu là agent; không đặt README trong `.claude/agents/` hay `.claude/commands/` (quyết định chủ kit 22; [doc-standard-core.md](doc-standard-core.md) mục 14).

| Mã | Việc | Xong khi | Hiệu lực |
|---|---|---|---|
| CK-KICKOFF-07 | Copy bằng `tools/kickoff-copy.mjs` ở repo kit (không copy tay; tên gói qua `--name`); đối chiếu với bảng trên; bản đồ `docs/qa-kit/README.md` điền từ khung `template-qa-kit-map-core.md`. Còn mở được repo kit: chạy `node tools/check-kit.mjs --project=<thư mục đồ án>` ở đó (file thiếu, thừa, link) | Agent `intake`, agent của "Agent tham gia" ở `.claude/agents/`; file core, topic, `readme-*.md`, bản đồ ở `docs/qa-kit/`. (Khuyến nghị, W bài học 2, 3): `package.json` có tên gói; lệnh điều phối, bản đồ ghi nhãn phiên bản kit (`pipeline-principles-core.md` mục 7) | Bắt buộc |
| CK-KICKOFF-08 | Không copy agent ngoài danh sách của topic và `intake` (agent không liên quan có thể bị gọi nhầm) | `.claude/agents/` không có file thừa | Bắt buộc |
| CK-KICKOFF-09 | Link trong `docs/qa-kit/` mở được: chỉ trỏ tên file cùng thư mục | Máy kiểm tài liệu của topic không báo link hỏng | Bắt buộc |
| CK-KICKOFF-10 | Đồ án không link tới kit (kit có thể private) | Tìm đường dẫn repo kit trong đồ án ra 0 kết quả | Bắt buộc |
| CK-KICKOFF-21 | Dòng `tools:` của agent chung (không gắn công cụ) ghép công cụ của topic lúc copy, theo bảng công cụ của topic; agent gắn công cụ giữ `tools:` như trong kit | Mỗi agent trong `.claude/agents/` có đúng công cụ gốc cộng lớp của topic; kiểm bằng `node tools/check-kit.mjs --project=<thư mục đồ án>` khi còn mở được repo kit | Bắt buộc |

## 3. Bước 0: dựng dự án

Bước 0 làm một lần cho cả repo, theo `pipeline-<topic>.md` (bước 0) và `tooling-<topic>.md`.

| Mã | Việc | Xong khi | Hiệu lực |
|---|---|---|---|
| CK-KICKOFF-11 | Dựng dự án từ code mẫu của topic (đã copy nguyên), chỉnh theo `tooling-<topic>.md` mục "Code mẫu: việc cần chỉnh" khi đã biết hệ thống test; chỉ cài thứ cần dùng, cài thêm phải hỏi (C-44); chạy thử mọi lệnh đã ghi (C-01) | Test seed / smoke pass; đổi địa chỉ hệ thống sang sai thì test đó fail (C-02); CI xanh | Bắt buộc |

## 4. Khung `CLAUDE.md` của đồ án

| Mã | Việc | Xong khi | Hiệu lực |
|---|---|---|---|
| CK-KICKOFF-12 | Viết `CLAUDE.md` của đồ án theo khung dưới, trỏ tới `docs/qa-kit/`; dòng **Phiên bản kit** chép nhãn `kickoff-copy.mjs` in ra (cùng giá trị dòng **Phiên bản kit** của `docs/qa-kit/README.md`) | Đủ các mục của khung; không còn `<…>` | Bắt buộc |

````markdown
# CLAUDE.md: <tên đồ án>

<Một câu: đồ án test hệ thống gì, bằng công cụ gì, với pipeline AI agent.>

- **Phiên bản kit**: <nhãn kickoff-copy.mjs in ra: vX.Y.Z hoặc vX.Y.Z-dev+sha7, có thể thêm .dirty>
- **Topic**: <topic>
- **Bản công khai để tham khảo**: <tên hệ thống, link công khai của cùng phiên bản; không có thì repo nguồn>
- **Môi trường chạy test**: <URL; dùng chung hay riêng; lý do khi khác bản công khai>
- **Người duyệt**: <tên / vai ở HITL, người quyết priority>

## Đọc trước
1. `CLAUDE.md` này.
2. `docs/qa-kit/rules-core.md`, rồi `docs/qa-kit/rules-<topic nền>.md` (khi có topic nền), rồi `docs/qa-kit/rules-<topic>.md`.
3. `docs/qa-kit/pipeline-principles-core.md`, rồi `docs/qa-kit/pipeline-<topic>.md`.
4. `docs/qa-kit/lessons-learned-core.md`, rồi `docs/qa-kit/lessons-learned-<topic nền>.md` (khi có topic nền), rồi `docs/qa-kit/lessons-learned-<topic>.md`.
5. `docs/qa-kit/doc-standard-core.md`.
6. Khi cần: `tooling-<topic>.md`, `guide-*`, `mcp-<topic>.md`, `glossary-*`, `template-*`, `sources-core.md` trong `docs/qa-kit/`; chưa biết file nào ở đâu: bản đồ `docs/qa-kit/README.md`, rồi `readme-*.md` của nhóm cần tra.

Hai file nói khác nhau: theo thứ tự hiệu lực ở `docs/qa-kit/rules-core.md` mục 1 (rules, rồi pipeline, rồi orchestrator, rồi agent).

## Cấu trúc
- Tài liệu kit: `docs/qa-kit/` (bản đồ: `docs/qa-kit/README.md`)
- <thư mục agent, thư mục kết quả của feature, thư mục code test, tài liệu khác>

## Lệnh
<lệnh chạy, lần chạy chính thức, chạy thử, máy kiểm tài liệu, kiểm kiểu, lint, RTM>

## Bắt đầu chức năng mới
- Yêu cầu test mới: chạy tiếp nhận `[0a]` trước; không gửi request tới hệ thống khi `intake.md` chưa có `Chốt HITL #0` (`docs/qa-kit/pipeline-principles-core.md` mục 3.2).
- Đặt tên `<feature>` theo `pipeline-<topic>.md`.
- Số `BUG-xx` trống tiếp theo: <BUG-01>.
- <quy ước riêng của đồ án>

## Xử lý phát hiện review, báo tiến độ, tài liệu
Theo `docs/qa-kit/rules-core.md` C-24 đến C-34 (ngôn ngữ tài liệu: <tiếng Việt / khác>).

## Git
- Hỏi người dùng trước mỗi commit và push (C-35).
- Tác giả commit: `<Tên> <<email noreply>>`; không thêm dòng `Co-Authored-By` (C-37).
- <nhánh chính, cách gộp PR (C-38)>
````

## 5. Mục đầu tiên của `docs/ai-log.md`

| Mã | Việc | Xong khi | Hiệu lực |
|---|---|---|---|
| CK-KICKOFF-13 | Tạo `docs/ai-log.md` theo khuôn dưới; mục đầu tiên ghi nhãn phiên bản kit đã dùng (như `CLAUDE.md`), topic, ngày | File có mục #1; mỗi mục sau đủ cột "Tổng hợp" và phần "Chi tiết" | Bắt buộc |

````markdown
# Nhật ký dùng AI (AI usage log)

Nhật ký dùng AI: AI đã làm gì, sai ở đâu, người kiểm soát thế nào.

- **Công cụ**: <AI trợ lý chính, công cụ MCP>
- **Số mục**: <n> (#1 → #n)
- **Cách ghi**: mỗi mục một dòng ở "Tổng hợp" (việc, AI đóng góp, sai sót, kiểm soát của người); mục quan trọng có thêm phần "Chi tiết"

## Tổng hợp
| # | Ngày | Việc | AI đóng góp | Sai sót / rủi ro phát hiện | Kiểm soát của người |
|---|---|---|---|---|---|
| 1 | <yyyy-mm-dd> | Mở đồ án từ kit <nhãn phiên bản kit>, topic <topic> | Copy kit, dựng bước 0 | – | Người dùng duyệt phiếu setup-env |

## Chi tiết

### #n: <tên ngắn của sự cố>
- **Chuyện xảy ra**: …
- **Phát hiện**: … (ai, bằng cách nào)
- **Xử lý**: …
- **Bài học**: …
- **Phạm vi**: chung / riêng topic (điền lúc đóng đồ án, CK-CLOSE-07)

## Ghi chú
- Mục đích: AI được dùng có kiểm soát. Mọi kết quả AI đều được kiểm chứng trước khi chấp nhận.
````

## 6. Kế hoạch test và họp khởi động

| Mã | Việc | Xong khi | Hiệu lực |
|---|---|---|---|
| CK-KICKOFF-14 | Viết kế hoạch test từ [template-test-plan-core.md](template-test-plan-core.md) | Mục 1–12 có nội dung hoặc ghi "không áp dụng" kèm lý do | Bắt buộc |
| CK-KICKOFF-15 | Họp khởi động (hoặc phiên chat tương đương) theo chương trình dưới, ghi biên bản vào phụ lục của kế hoạch test | Bảng quyết định và bảng việc cần làm có người chốt, hạn | Khuyến nghị |
| CK-KICKOFF-16 | Viết requirement của feature đầu tiên theo mẫu requirement của topic; AC đúng dạng máy đọc được (topic `web-api-playwright`: `- **AC-n**: …`) | Máy kiểm tài liệu của topic đọc được mọi AC | Bắt buộc |
| CK-KICKOFF-17 | qa-reviewer soát kế hoạch theo họ CK-PLAN, ghi `reviews/review-test-plan.md`; chạy `/qa-orchestrator <feature>` cho feature đầu tiên; người duyệt duyệt kế hoạch ở phiếu HITL #1 của feature đó (mục bắt buộc, không phải cổng riêng; [pipeline-principles-core.md](pipeline-principles-core.md) mục 3) | Kế hoạch ghi trạng thái đã duyệt và ngày trước bước 2; có `reviews/review-test-plan.md` | Bắt buộc |

**Chương trình họp khởi động** (30 phút; chủ trì và quyết định: người duyệt; ghi biên bản: orchestrator; soát kế hoạch: qa-reviewer):

| Thời gian | Nội dung | Đầu ra |
|---|---|---|
| 0 → 5 phút | Mục tiêu và bối cảnh | Mục tiêu kiểm thử của đợt (mục 1 của kế hoạch) |
| 5 → 10 phút | Phạm vi: chọn tính năng / trang, trong / ngoài phạm vi | Danh sách tính năng + mã feature |
| 10 → 17 phút | Rủi ro và chiến lược theo tính năng | Bảng mục 3 có mức rủi ro và kỹ thuật |
| 17 → 21 phút | Môi trường và dữ liệu | Dữ liệu mẫu, biến môi trường, ngân sách request |
| 21 → 25 phút | Tiêu chí bắt đầu / kết thúc | Requirement có AC; tiêu chí chập chờn |
| 25 → 28 phút | Vai trò và điểm duyệt | Xác nhận RACI, các cổng HITL (HITL #0 đã chốt, #1 → #3, cổng riêng của topic) |
| 28 → 30 phút | Câu hỏi mở, việc cần làm | Bảng quyết định và bảng việc cần làm |

## 7. Đóng đồ án hoặc kết thúc đợt test

Hoạt động hoàn tất theo ISTQB CTFL v4.0.1 mục 1.4.1; đầu ra theo mục 1.4.3: báo cáo hoàn tất, việc cần cải tiến, bài học, yêu cầu thay đổi.

| Mã | Việc | Xong khi | Hiệu lực |
|---|---|---|---|
| CK-CLOSE-01 | Bug chưa sửa chuyển thành mục backlog hoặc yêu cầu thay đổi, có chủ và trạng thái | Mọi bug Open có chủ, trạng thái, nơi theo dõi | Khuyến nghị |
| CK-CLOSE-02 | Testware dùng lại được (test case, dữ liệu, Page Object hay tương đương, script tái hiện) được đánh dấu, lưu trữ hoặc bàn giao | Danh sách testware dùng lại ghi trong báo cáo hoàn tất | Khuyến nghị |
| CK-CLOSE-03 | Môi trường đưa về trạng thái đã thỏa thuận: dữ liệu test đã dọn, cấu hình đã khôi phục và đọc lại (C-45) | Kết quả dọn / khôi phục ghi trong báo cáo | Khuyến nghị |
| CK-CLOSE-04 | Chọn vài test xanh lâu ngày, cố tình làm hỏng một lần ở thư mục nháp, xem test có đỏ (C-02) | Kết quả ghi vào mục bài học của báo cáo | Khuyến nghị |
| CK-CLOSE-05 | Viết báo cáo hoàn tất cấp repo từ [template-test-completion-report-core.md](template-test-completion-report-core.md) (`docs/test-completion-report-<đợt>.md`); số liệu sinh bằng script (C-14); orchestrator lập, qa-reviewer soát (`reviews/review-completion-<đợt>.md`) | Review của qa-reviewer không còn Nghiêm trọng hay Lớn | Khuyến nghị |
| CK-CLOSE-06 | Người duyệt duyệt báo cáo hoàn tất và danh sách commit cuối (C-35) | Báo cáo ghi người duyệt, ngày | Khuyến nghị |
| CK-CLOSE-07 | Đánh dấu mỗi mục `docs/ai-log.md` là "chung" hay "riêng topic"; tách quy tắc làm việc, sự cố, sự thật của hệ thống ([lessons-learned-core.md](lessons-learned-core.md) mục 3.2) | Mọi mục ai-log có dòng **Phạm vi** | Bắt buộc |
| CK-CLOSE-08 | Gửi về repo kit: phiên bản kit đã dùng, danh sách bài học "chung" / "riêng topic", đề xuất quy tắc mới kèm bằng chứng | Người dùng xác nhận đã chuyển; kit làm tiếp theo [lessons-learned-core.md](lessons-learned-core.md) mục 3.3 | Bắt buộc |

## Nguồn

- Mục 1, 2:
  - bản gom `AGENTS.md` mục 2–4, 6: chọn topic, bảng copy, tự chứa, không link về kit (bản gom: commit mốc của repo kit, chỉ ở kit, [sources-core.md](sources-core.md) mục 1);
  - README thư mục và bản đồ `docs/qa-kit/README.md` theo quyết định chủ kit 22 (nguồn K); topic dự kiến theo quyết định chủ kit 18;
  - L `MyHanhThem/yeu-cau-build-he-thong-qa.md` mục 0 (ô phiếu đầu vào: tài khoản test, repo đích, người duyệt).
- Mục 3: L `MyHanhThem/yeu-cau-build-he-thong-qa.md` mục 5 "Bước 0", mục 2 (dùng lại khung có sẵn); lời dặn 4.
- Mục 4: cấu trúc mục của P `CLAUDE.md` (Cấu trúc, Lệnh, Bắt đầu chức năng mới, Xử lý phát hiện, Báo cáo tiến độ, Quy ước tài liệu, Git); thứ tự đọc theo hướng dẫn hợp nhất v0.1 (nguồn K).
- Mục 5: nguồn P: `docs/ai-log.md` phần mở đầu, "Tổng hợp", nhãn của "Chi tiết", "Ghi chú"; dòng **Phạm vi** mới (phân loại lúc đóng đồ án).
- Mục 6: nguồn P: `docs/ke-hoach-kiem-thu.md` (khung mục 1–12; phụ lục "biên bản họp khởi động mẫu", chương trình giữ nguyên thời lượng, đổi chữ riêng của The Internet thành chung); dạng AC từ P `CLAUDE.md` mục "Bắt đầu chức năng mới".
- Sửa sau soát v0.1: bảng copy liệt kê agent của topic, nói orchestrator là lệnh, chỉ lấy phần trong khung bản đồ, chỉnh code mẫu ở bước 0 (ST-08, ST-11, ST-12); CK-KICKOFF-11 bỏ vế `CLAUDE.md` (SP-10); khung `CLAUDE.md` nhắc bản đồ và thứ tự hiệu lực (SP-04, ST-13); nơi lưu báo cáo, review hoàn tất (SP-11); mở đầu bỏ nhãn Nguồn (SP-12).
- Sửa sau soát v0.1 lượt 2: CK-KICKOFF-17 trỏ họ CK-PLAN và `reviews/review-test-plan.md` (R2-13); bảng copy nói rõ code mẫu copy cả thư mục con, file ẩn (ST-26).
- Sửa theo bài học của đồ án đầu tiên dựng từ kit (Khuyến nghị cho phần thêm; nguồn W, [sources-core.md](sources-core.md) mục 2.8):
  - bài học 3: CK-KICKOFF-07 đặt tên gói lúc copy, K21 cảnh báo tên gói giữ chỗ;
  - bài học 2: nhãn phiên bản kit điền lúc copy vào khuôn trạng thái và bản đồ, chép vào `CLAUDE.md` và mục #1 của ai-log (CK-KICKOFF-12, 13; soát bài học W, RW-01); phần thêm của CK-KICKOFF-07 ghi Khuyến nghị (RW-09);
  - bài học 16: khung `CLAUDE.md` tách bản công khai để tham khảo và môi trường chạy test.
- Sửa sau chạy thử cụm 8-0: duyệt kế hoạch gộp vào phiếu HITL #1 của feature đầu (CK-KICKOFF-17, sơ đồ), copy bằng script (CK-KICKOFF-07), đích `scheme://host:cổng` trong file có commit (CK-KICKOFF-20), `.env` không bắt buộc (CK-KICKOFF-03): soát cụm 8-0 R8-01, R8-06, R8-10, R8-13.
- Sửa ở v0.2 (cụm 8-0): tiếp nhận và HITL #0 (CK-KICKOFF-18 → 20; CK-KICKOFF-01, 02 lấy giá trị từ `intake.md`), sơ đồ luồng mở đồ án, chương trình họp: quyết định chủ kit 25, 30. Bảng copy: lệnh điều phối theo topic, ghép `tools:` (CK-KICKOFF-21), agent `intake` luôn copy, topic nền: hướng dẫn PM v0.2 mục 1.7, 3.1, quyết định chủ kit 24, 30.
- Mục 7: O ISTQB CTFL v4.0.1 mục 1.4.1, 1.4.3 (https://www.istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf); ADD-07, ADD-06 (phần môi trường), ADD-12, AGT-01 theo kết luận soát QA; người duyệt báo cáo và cổng commit cuối do soát QA thêm; CK-CLOSE-07, 08 theo bản gom `AGENTS.md` mục 5 (chỉ ở kit).
