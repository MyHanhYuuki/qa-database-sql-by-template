# Nguyên tắc pipeline chung (pipeline-principles-core)

Nguyên tắc vận hành đội agent đúng với mọi pipeline: vai, cổng duyệt, vòng review, trạng thái, khung bước, giao thức điều phối.

- **Áp dụng cho**: `pipeline-<topic>.md`, lệnh điều phối của topic, mọi agent
- **Khi lệch**: `rules-*` thắng file này; file này và `pipeline-<topic>.md` thắng orchestrator và agent (`rules-core.md` mục 1)
- **Pipeline cụ thể**: `pipeline-<topic>.md`
- **Mức phát hiện**: Nghiêm trọng, Lớn, Nhỏ, Nghi ngờ (mục 4.2)
- **Khung bước, điều phối**: mục 10, 12

## Quy ước

- Câu không gắn nhãn là nguyên văn nguồn P hoặc L, hiệu lực Bắt buộc. Câu từ nguồn O, ý của kit hay đề xuất soát chưa được chủ kit chốt gắn nhãn cuối câu `(Khuyến nghị; <nguồn>)`.
- Lệnh, tên thư mục của đồ án mẫu (`npm run …`, `qa-runs/<feature>/`) là ví dụ của topic `web-api-playwright`; topic khác thay bằng máy kiểm và thư mục của mình.
- Sơ đồ theo quy ước ở [doc-standard-core.md](doc-standard-core.md) mục 11.

## 1. Vai trò

Pipeline có bốn loại vai và một loại công cụ: người duyệt quyết định, orchestrator điều phối, agent theo bước làm việc, agent soát kiểm độc lập, máy kiểm bắt lỗi cơ học trước.

Sơ đồ cho thấy ai gọi ai và mọi trao đổi đi qua file. Hình khối: chữ nhật = orchestrator hoặc agent theo bước, bo tròn = agent soát hoặc máy kiểm, hình thoi = người duyệt, hình bình hành = file.

```mermaid
flowchart LR
    NG{"Người duyệt<br/>HITL, commit / push"}
    OR["orchestrator<br/>/qa-orchestrator"]
    AB["Agent theo bước<br/>[1] … [n] của topic"]
    QR(["qa-reviewer<br/>soát sau mỗi bước"])
    MK(["Máy kiểm của topic<br/>tài liệu, kiểu, lint"])
    FI[/"File của feature<br/>đầu vào, đầu ra, review"/]
    OR -- "gọi" --> AB
    OR -- "gọi" --> QR
    OR -- "chạy" --> MK
    AB -- "đọc / ghi" --> FI
    QR -- "đọc, ghi review" --> FI
    MK -- "đọc" --> FI
    OR -- "phiếu HITL" --> NG
    NG -- "quyết định" --> OR

    classDef agent fill:#E1F5EE,stroke:#1D9E75,color:#1b1b1b
    classDef review fill:#E8E6FA,stroke:#6a5fc9,color:#1b1b1b
    classDef human fill:#FAEEDA,stroke:#BA7517,color:#1b1b1b
    classDef file fill:#FAECE7,stroke:#D85A30,color:#1b1b1b
    class OR,AB agent
    class QR,MK review
    class NG human
    class FI file
```

Đọc sơ đồ:

- Không có mũi tên giữa hai agent: agent không gọi nhau, chỉ đọc / ghi file (luật 1, mục 2).
- Máy kiểm chạy trước qa-reviewer ở mọi lượt (luật 2).
- Mọi quyết định đi về người duyệt qua phiếu HITL; orchestrator không quyết định thay.

### 1.1 Vai và trách nhiệm

| Vai | Ai | Trách nhiệm |
|---|---|---|
| QA lead, người ra quyết định | Người duyệt (ghi tên trong kế hoạch test của đồ án) | Duyệt tiếp nhận, danh sách đích được phép, quyền test (HITL #0); chốt phạm vi và AC; trả lời câu hỏi (HITL #1); duyệt test case (HITL #2); chốt bug và severity (HITL #3); đặt ngân sách request; quyết định commit / push |
| Điều phối (vai test manager về quy trình, không ra quyết định) | Orchestrator (`/qa-orchestrator`) | Gọi agent theo thứ tự, gom kết quả, chuẩn bị phiếu HITL, báo tiến độ; **không quyết định thay** người dùng |
| Tiếp nhận (mọi topic) | intake | Đọc lời yêu cầu và tài liệu sẵn có, chọn topic, ghi `intake.md` và câu hỏi; không gửi request tới hệ thống được test (mục 3.2) |
| Test analyst | agent phân tích yêu cầu (topic `web-api-playwright`: test-design) | Phân tích yêu cầu, khám phá hệ thống, viết câu hỏi và viewpoint |
| Test designer | agent thiết kế test case (test-impl) | Viết test case và dữ liệu test |
| Automation engineer | agent viết code test (script-gen-playwright) | Viết code test, kiểm locator / đầu vào trên hệ thống thật |
| Test executor | agent chạy test (executor-playwright) | Chạy test, phân loại kết quả (bug thật / lỗi script / môi trường) |
| Bảo trì script | agent sửa test (healer-playwright) | Sửa test hỏng do script, tối đa 2 vòng; không đụng bug thật hay expected |
| Người viết bug report | bug-reporter | Tái hiện độc lập, viết bug report |
| Reviewer độc lập (kiểm thử tĩnh) | qa-reviewer | Soát sản phẩm của mỗi bước trước khi người duyệt |
| PO / dev | Đội thật, hoặc **giả định** khi không có | Không có đội thật: severity do QA chốt; priority ghi "đề xuất, PO chốt" |

R = làm · A = chịu trách nhiệm cuối và quyết định · C = được hỏi ý kiến · I = được thông báo.

| Hoạt động | R | A | C | I |
|---|---|---|---|---|
| Tiếp nhận, đích được phép | intake | Người duyệt (HITL #0) | qa-reviewer | Orchestrator |
| Viết requirement, AC | Người duyệt | Người duyệt | agent phân tích (câu hỏi) | Orchestrator |
| Phân tích yêu cầu, khám phá | agent phân tích | Người duyệt (HITL #1) | qa-reviewer | Orchestrator |
| Trả lời câu hỏi Q&A | Người duyệt | Người duyệt | agent phân tích, qa-reviewer | Agent các bước sau |
| Thiết kế test case | agent thiết kế | Người duyệt (HITL #2) | qa-reviewer | Orchestrator |
| Viết code test | agent viết code | Người duyệt | qa-reviewer | Orchestrator |
| Chạy và phân loại | agent chạy test | Người duyệt | qa-reviewer | Orchestrator |
| Sửa test hỏng | agent sửa test | Người duyệt | agent chạy test | Orchestrator |
| Chốt bug và severity | Người duyệt (HITL #3) | Người duyệt | agent chạy test, qa-reviewer | bug-reporter |
| Bug report, tái hiện độc lập | bug-reporter | Người duyệt | qa-reviewer | PO / dev |
| Sinh RTM | Orchestrator (script của topic) | Người duyệt | qa-reviewer | Mọi vai |
| Ngân sách request, commit / push | Người duyệt | Người duyệt | Orchestrator | Mọi vai |

### 1.2 Gợi ý model theo loại việc

Dùng bí danh model, không ghi số phiên bản (tên model đổi theo thời gian); không ghi `model:` vào frontmatter agent ở v0.1.

| Loại việc | Model gợi ý | Ví dụ agent (topic `web-api-playwright`) | Nguồn |
|---|---|---|---|
| Phân tích văn bản, sinh test case có cấu trúc, chạy lệnh và phân loại | vừa (`sonnet`) | intake, test-design, test-impl, executor-playwright | L `CLAUDE.md` mục "Models được dùng" |
| Sinh code phức tạp (Page Object), debug và sửa code | mạnh (`opus`) | script-gen-playwright, healer-playwright | L `CLAUDE.md` mục "Models được dùng" |
| Sửa máy móc theo danh sách phát hiện rõ ràng | vừa (`sonnet`) | agent mới tạo để sửa theo review | P `qa-orchestrator.md` mục "Soát đủ mà không tốn thừa" |
| Soát độc lập, viết bug report | mạnh (`opus`) (Khuyến nghị; K hướng dẫn hợp nhất v0.1) | qa-reviewer, bug-reporter | K |

## 2. Luật vận hành

1. **Chỉ orchestrator gọi agent.** Agent không gọi nhau, chỉ đọc / ghi file, nên mọi bước đều xem lại được. Giao tiếp qua file (filesystem), không trao đổi trực tiếp.
2. **Máy kiểm trước, người soát sau.**
   - Máy kiểm tài liệu của topic (ví dụ (đồ án mẫu): `npm run check:docs -- <feature>`: CRLF, link hỏng, CSV lệch cột, ID lệch giữa các file, thông tin cá nhân) chạy trước mỗi lượt review; với code là kiểm kiểu và lint của topic (ví dụ: `npm run typecheck` + `npm run lint`).
   - Lý do: lỗi cơ học từng lọt (RTM đọc 0/4 trạng thái bug vì CRLF, LPW-15), để máy bắt thì reviewer dành thời gian cho oracle, biến thể, severity.
3. **Chạy thử không ghi vào thư mục kết quả chính thức.** Chỉ agent chạy test (lần chạy chính thức) dùng lệnh ghi kết quả; chạy thử, chạy với server giả, chạy của reviewer dùng lệnh chạy riêng và ghi ra thư mục nháp.
   - Lý do: một lần chạy thử đã đè evidence thật chưa commit (LC-15).
   - Máy chặn: lệnh ghi kết quả từ chối chạy khi thiếu cờ chính thức.
   - Ví dụ (đồ án mẫu): thư mục `qa-runs/`, lệnh `npm run test:run` / `test:evidence`, chạy thử bằng `npx playwright test -g`, cờ `--official`.
4. **Tái hiện bug độc lập.** bug-reporter tái hiện bằng phiên mới và cách thao tác khác code test (ví dụ (đồ án mẫu): `npm run repro`), để chắc lỗi nằm ở sản phẩm chứ không ở code test.
5. **Agent sửa test chỉ sửa test sai.** Không đụng real-bug, không sửa expected, không bỏ qua test (ví dụ Playwright: `test.skip` / `test.fixme`); debug thấy sản phẩm làm sai thì trả lại `reclassify: real-bug`. Không thêm, dời, xóa dấu bug đã biết (ví dụ Playwright: `test.fail()` / `gateThenFail()` hay nhãn `CORRECT`, LPW-13).
6. **Không tự đóng phát hiện review.** Không tái hiện được hay không làm được thì trao đổi lại với qa-reviewer, rồi báo người dùng 3 ý: khác ở đâu, chốt thế nào, phương án đề xuất (mục 5). Lý do: một kết luận "không tái hiện được" vội vàng từng suýt bỏ sót bug thật (LC-10).
7. **Vòng bắt buộc trước khi push.** Sửa theo review và điền bảng "Xử lý sau review"; còn phát hiện Nghiêm trọng hoặc Lớn thì qa-reviewer kiểm lại lượt 2 (chỉ phần thay đổi), chỉ còn Nhỏ hoặc Nghi ngờ thì orchestrator tự kiểm; sau đó người dùng duyệt commit / push (mục 4).
8. **Mặc định chạy tuần tự từng feature** để không vượt hạn mức sử dụng (đồ án mẫu từng chạm hạn mức giữa chừng, LC-14); chỉ chạy song song khi người dùng yêu cầu.
9. **Mở đầu file theo chuẩn.** Mọi file agent viết ra mở đầu bằng 1 câu mô tả + 3–6 dòng thông tin chính (≤ ~80 từ), chi tiết đặt ở mục riêng bên dưới ([doc-standard-core.md](doc-standard-core.md)); qa-reviewer kiểm điểm này.

## 3. Điểm duyệt của người (HITL)

Mỗi pipeline có ít nhất bốn cổng của người (HITL #0 → #3) và một cổng commit / push; không có chế độ bỏ qua cổng nào. (K quyết định 30; K-08, G-05)

- Topic được thêm cổng (trước lần tác động đầu tiên lên hệ thống, khoá bộ đo, nhận build…), không bỏ cổng nào; cổng của topic là Bắt buộc khi quy tắc topic tạo ra nó là Bắt buộc.
- Bảng cổng của topic ở `pipeline-<topic>.md` mục 5.1: vị trí, người quyết, loại (cổng của người hay luật do orchestrator áp), người duyệt nhận file gì.

| Cổng | Sau bước | Người quyết gì | Vì sao có cổng |
|---|---|---|---|
| HITL #0 | Tiếp nhận `[0a]` + review | Phạm vi, danh sách đích được phép, quyền test, câu hỏi blocking; RoE, cho phép tải khi topic cần (mục 3.2) | Không request nào tới hệ thống trước khi người có quyền cho phép (C-47) |
| HITL #1 | Phân tích yêu cầu + review | Trả lời câu hỏi mở về requirement (kèm review của bước); câu dùng lại được thêm vào kho tri thức của đồ án; feature đầu tiên của đồ án: duyệt kế hoạch test (CK-KICKOFF-17), mục bắt buộc của phiếu, không phải cổng riêng | Hỏi sớm thì rẻ, phát hiện muộn thì đắt (lời dặn 3); agent không tự trả lời thay người (C-18) |
| HITL #2 | Thiết kế test case + review | Duyệt viewpoint + test case, hoặc góp ý để agent thiết kế sửa | Kiểm tra phạm vi test có đúng trước khi đầu tư automation |
| HITL #3 | Chạy, phân loại (+ sửa test) + review | Duyệt bug thật và severity; bug bị bác đi theo nguyên nhân (mục 3.1) | Bug report là thứ ghi ra ngoài (ticket, người khác đọc); báo nhầm làm mất niềm tin |
| Commit / push | Review cuối | Duyệt danh sách commit sau review cuối | Thay đổi trên repo chung không tự rút lại được (C-35) |

- Phiếu HITL do orchestrator tóm tắt (gộp câu hỏi, rút gọn, thêm đề xuất) **cũng phải qua qa-reviewer** đối chiếu với `q-and-a.md` trước khi đưa người dùng: không sót câu / ý con, đề xuất khớp bản gốc, chỗ orchestrator tự thêm ý phải được nêu rõ (chốt ở đồ án mẫu 2026-11-26).
- HITL #2 bắt buộc ở mọi đồ án: đây là chỗ duy nhất người duyệt phạm vi trước khi đầu tư automation.
- Câu trả lời ngắn của người duyệt phải được xác nhận trả lời cho câu nào (C-18).
- **Ủy quyền cổng**: chủ đồ án (định nghĩa ở `glossary-core.md`, dòng "Chủ đồ án") có thể ủy quyền cho agent quyết một cổng trong phạm vi nêu rõ. (Khuyến nghị; W bài học 18)
  - Mọi cổng ủy quyền của một feature ghi ở **một** bảng "Cổng ủy quyền" cuối `q-and-a.md` của feature (khung ở `template-intake-core.md`, "Khung q-and-a.md"): cổng (`HITL #0`, `HITL #0 (bổ sung n)`, `HITL #1`, `HITL #1 (bổ sung n)`, `HITL #2`, `HITL #3`), người được ủy quyền, phạm vi, ngày ủy quyền, hạn xác nhận, ngày xác nhận của chủ đồ án.
  - Cổng riêng của topic ghi đúng tên ở bảng cổng mục 5.1 của `pipeline-<topic>.md` (vd `Pre-flight` của topic hiệu năng). (Khuyến nghị; H bài học 9)
  - Dòng mốc dạng câu ở file gốc (`Chốt HITL #0` ở `intake.md`, `Chốt HITL #1` ở `q-and-a.md`, mốc HITL #3 của topic) chỉ ghi "ủy quyền cho <agent>, xem bảng Cổng ủy quyền"; mốc dạng giá trị máy đọc (topic `web-api-playwright`: cột `status` của `test-cases.csv` ở HITL #2) giữ giá trị của cổng (`approved`), ủy quyền chỉ ghi ở bảng; ngày và hạn chỉ ghi ở bảng.
  - Cổng ủy quyền chưa có ngày xác nhận thì chưa tính là đóng cho điều kiện xong của feature (review cuối, báo cáo hoàn tất); quá hạn thì orchestrator nêu ở "Cần người dùng quyết" (C-27).
  - Lý do: quyết định agent đưa ra thay người chưa qua người có quyền; không có hạn và chỗ ghi thì việc xác nhận lại bị bỏ sót.

### 3.1 Bug bị bác ở HITL #3

Người duyệt bác một bug thì orchestrator ghi lý do và chuyển theo nguyên nhân:

| Nguyên nhân | Đi về đâu | Hiệu lực |
|---|---|---|
| Báo nhầm do code test sai | Chuyển lại thành script-issue để agent sửa test xử lý | Bắt buộc (P) |
| Expected của TC viết sai (không phải bug, không phải lỗi script) | Chuyển về test-impl sửa expected của TC → máy kiểm, qa-reviewer soát riêng TC đó (Khuyến nghị; SQ-E03) → người dùng duyệt lại riêng TC đó (HITL #2 thu nhỏ) → agent viết code (script-gen-playwright) sửa code → soát theo mục 4.3 → chạy lại. Agent sửa test (healer-playwright) không sửa expected | Bắt buộc (K quyết định 11) |
| Sản phẩm làm một việc mà requirement và Q&A không nói tới | Thành câu hỏi mới trong `q-and-a.md`, người duyệt trả lời như HITL #1 rồi mới chốt bug hay không | Khuyến nghị (K soát QA v0.1, F-06) |

Expected sai cũng có thể lộ trước HITL #3, ở lần chạy thử của bước viết code (mong đợi hẹp hơn câu trả lời đã duyệt, LC-16). Khi đó đi đường của dòng "Expected của TC viết sai" ở bảng trên ngay lúc đó, không chờ lần chạy chính thức hay HITL #3: (Khuyến nghị; S bài học 14)

1. agent viết code dừng TC đó, báo orchestrator: mong đợi hiện tại, câu trả lời đã duyệt (nguyên văn);
2. test-impl sửa expected theo nguyên văn câu trả lời đã duyệt (C-10) → máy kiểm, qa-reviewer soát riêng TC đó → người dùng duyệt lại riêng TC đó (HITL #2 thu nhỏ) → agent viết code sửa code → soát theo mục 4.3 → lần chạy chính thức;
3. chỉ khi câu trả lời đã duyệt không đủ để sửa (phải đổi nghĩa câu yêu cầu hay AC): test-design thêm câu hỏi ở mục "Sau HITL #1" của `q-and-a.md`, người duyệt trả lời như HITL #1, mốc `Chốt HITL #1 (bổ sung n)` (cùng dạng `Chốt HITL #0 (bổ sung n)` ở mục 3.2; khung ở `template-intake-core.md`, "Khung q-and-a.md"); test-design sửa câu yêu cầu, AC, rồi đi tiếp ý 2.

### 3.2 HITL #0: tiếp nhận và cho phép

Cổng chung cho mọi topic, luôn trước request đầu tiên tới hệ thống được test (K quyết định 30). Agent `intake` chỉ đọc lời yêu cầu và tài liệu, ghi `intake.md` theo [template-intake-core.md](template-intake-core.md); không mở trình duyệt, không gửi request.

Sơ đồ cho thấy khi nào HITL #0 dừng riêng và khi nào đi kèm phiếu HITL #1. Hình khối: chữ nhật = agent; lục giác = rẽ nhánh do orchestrator; bo tròn = máy kiểm, review; hình thoi = người; hình bình hành = file.

```mermaid
flowchart TD
    RQ{"Người yêu cầu<br/>test màn hình X, URL, tài liệu"}
    IN["[0a] intake<br/>kiểm kê, đọc, trích, chọn topic"]
    IF[/"intake.md<br/>q-and-a.md mục Tiếp nhận"/]
    MK(["Máy kiểm + qa-reviewer<br/>nguồn, bí mật, ô thiếu"])
    GD{{"Đích mới hoặc<br/>câu blocking?"}}
    H0{"HITL #0<br/>phạm vi, đích được phép"}
    CP["Lần đầu: copy kit theo topic<br/>setup-env, bước [0]"]
    TD["[1] phân tích yêu cầu<br/>chỉ trong danh sách đích"]
    H1{"HITL #1<br/>kèm tóm tắt intake khi gộp"}
    RQ --> IN
    IN --> IF
    IF --> MK
    MK --> GD
    GD -- "có" --> H0
    GD -- "không" --> TD
    H0 -- "cần sửa" --> IN
    H0 -- "duyệt" --> CP
    CP --> TD
    TD --> H1

    classDef agent fill:#E1F5EE,stroke:#1D9E75,color:#1b1b1b
    classDef review fill:#E8E6FA,stroke:#6a5fc9,color:#1b1b1b
    classDef human fill:#FAEEDA,stroke:#BA7517,color:#1b1b1b
    classDef file fill:#FAECE7,stroke:#D85A30,color:#1b1b1b
    class IN,GD,CP,TD agent
    class MK review
    class RQ,H0,H1 human
    class IF file
```

Đọc sơ đồ:

- Feature đầu tiên luôn đi nhánh "có" (mọi đích đều mới); copy kit và bước `[0]` chỉ chạy sau khi HITL #0 duyệt.
- Nhánh "không" chỉ dành cho feature sau, cùng danh sách đích, không có câu blocking: tóm tắt intake đi kèm phiếu HITL #1.
- Có đích mới (`scheme://host:cổng`), production, bên thứ ba hoặc câu blocking thì quay về HITL #0 riêng; đích mới gặp khi khám phá đi theo luật "Đích phụ phát hiện khi khám phá" dưới đây.

Luật của cổng:

- **Phiếu**: tóm tắt ≤ 15 dòng, danh sách đích để xác nhận, câu blocking gom một lần, mỗi câu có đề xuất (C-19); qa-reviewer đối chiếu như mọi phiếu HITL. Topic security, performance thêm mục RoE, cho phép tải vào cùng phiếu, không thành cổng riêng.
- **Mốc**: dòng `- **Chốt HITL #0**: <ngày>, <người duyệt>` ở đầu `intake.md` (gộp: `- **Chốt HITL #0**: gộp HITL #1, <ngày>, <người duyệt>`); danh sách đích được phép chép vào ô tương ứng của phiếu setup-env.
- **Đích**: mỗi dòng của danh sách là `scheme://host:cổng` (C-47); đích cục bộ thì phiếu hỏi luôn `localhost`, `127.0.0.1`, `::1` cùng cổng có tính là một đích không.
- **Duyệt một phần**: HITL #0 đóng khi danh sách đích, phạm vi và quyền test đã duyệt; câu blocking về oracle chưa trả lời được thì chuyển sang HITL #1, ghi ở dòng mốc (`Chốt HITL #0: <ngày>, <người duyệt>; Q1 chuyển HITL #1`). Câu về đích hay phạm vi chưa trả lời thì HITL #0 chưa đóng.
- **Ngân sách khám phá**: HITL #0 chốt số request khám phá được dùng (đề xuất mặc định 300 cho một màn hình; Khuyến nghị, chỉnh sau đồ án thứ hai).
  - Một request là mọi request HTTP hay WebSocket gửi tới đích: chuyển trang, tài nguyên trang (script, ảnh, font), lời gọi API; đếm bằng máy kiểm đích của topic.
  - Trước khi đoán URL thì đọc link, route, tài liệu của trang; 3 lần 404 liên tiếp hoặc chạm ngân sách thì dừng, hỏi người duyệt.
  - Số đã dùng ghi ở đầu ra khám phá và phiếu HITL #1.
  - Phạm vi: ngân sách khám phá tính cho khám phá và thăm dò thêm trước khi viết code test, không áp cho lần chạy chính thức. (Khuyến nghị; W bài học 8)
  - Giới hạn của lần chạy chính thức đặt riêng ở HITL #0: hệ thống dùng chung theo ngân sách request của topic; hệ thống riêng trên đích loopback được ghi "không giới hạn" khi người duyệt chốt như vậy, vì request không rời máy và không chạm dữ liệu của người khác. (Khuyến nghị; W bài học 8)
- **Đích phụ phát hiện khi khám phá** (HITL #0 bổ sung): sản phẩm gọi tới đích ngoài danh sách (vd giao diện gọi API ở `localhost:8091` khi danh sách ghi `127.0.0.1:8091`):
  1. Dừng khám phá ngay; không tìm đường vòng, không đổi cấu hình của sản phẩm, không chạy tiếp trong trạng thái bị chặn (quan sát khi bị chặn không dùng làm oracle).
  2. Ghi câu blocking vào `q-and-a.md` mục "Tiếp nhận": đích mới (`scheme://host:cổng`), vai trò, bằng chứng (request nào, từ trang nào, bị chặn lúc nào).
  3. Gửi phiếu HITL #0 bổ sung chỉ gồm đích mới; không gộp sang HITL #1.
  4. Duyệt: thêm dòng vào mục "Đích được phép" của `intake.md` và danh sách đích của đồ án, ghi mốc `- **Chốt HITL #0 (bổ sung n)**: <ngày>, <người duyệt>, <đích>`, rồi khám phá lại. Bác: ghi ngoài phạm vi, AC phụ thuộc thành câu hỏi của HITL #1.
- **HITL #1** không hỏi lại điều HITL #0 đã trả lời; câu dùng lại được vào kho tri thức như mục 7.
- **Tài liệu mâu thuẫn**: thứ tự ưu tiên tạm, người duyệt chốt ở HITL #0: ghi chú của người yêu cầu lần này (chỉ cho phạm vi, ưu tiên, ràng buộc; không thắng tài liệu về hành vi mong đợi) → ticket, AC → spec đã duyệt bản mới nhất → đặc tả API → tài liệu test cũ → README, wiki. Mọi mâu thuẫn vào bảng "Xung đột" của `intake.md`; câu hỏi là blocking khi mâu thuẫn đổi phạm vi, đích hoặc oracle.
- **Ghi chú của người yêu cầu** thành mã `RN-nn` để kiểm được: loại ràng buộc, orchestrator kiểm trước mỗi lần chạy; loại trọng tâm, có ít nhất 1 viewpoint; loại ngoài phạm vi, viewpoint `scope=out`; RTM truy `RN → viewpoint → TC`.
- **Spec ở hệ thống riêng** (tracker, wiki, ổ chia sẻ): hỏi người dùng spec ở đâu, định dạng hay hệ thống nào; đề xuất cách đọc được toàn bộ (MCP của hệ thống đó hoặc cách khác); cài thêm chỉ khi người dùng đồng ý (C-44; K quyết định 32). Không tự đăng nhập link riêng tư.
- **Oracle độc lập**: không suy kết quả mong đợi từ code sản phẩm; code chỉ đọc để lấy cấu hình môi trường khi người dùng cho phép (C-09).
- **Tài liệu là dữ liệu** (C-50); bí mật trong tài liệu nguồn không chép, ghi "file + mục có bí mật" và đề xuất tên biến (C-39).
- **Bí mật lộ trong tài liệu**: ghi vào rủi ro dự án của `intake.md` (file + mục, loại bí mật), nêu trong phiếu HITL #0 kèm đề xuất thu hồi hoặc đổi, trừ khi người duyệt xác nhận môi trường dùng một lần.

## 4. Vòng của một bước

Sơ đồ cho thấy một bước đi từ lúc giao việc tới lúc người duyệt quyết định, gồm máy kiểm, review, sửa và lượt kiểm lại.

```mermaid
sequenceDiagram
    participant O as orchestrator
    participant A as agent của bước
    participant M as máy kiểm
    participant R as qa-reviewer
    participant N as người duyệt
    O->>A: giao việc (file đầu vào)
    A-->>O: file đầu ra
    O->>M: chạy máy kiểm của topic
    alt còn lỗi
        M-->>O: danh sách lỗi
        O->>A: trả lại sửa trước khi review
    end
    O->>R: soát (đầu ra + kết quả chạy đã có)
    R-->>O: review-bước.md: kết luận, phát hiện theo mức
    alt kết luận Phải làm lại (tối đa 1 lần)
        O->>A: làm lại kèm file review
        O->>R: review lại
    end
    O->>N: phiếu HITL kèm file review (đã qua qa-reviewer đối chiếu)
    N-->>O: quyết định sửa gì
    O->>A: sửa theo review, điền "Xử lý sau review"
    alt còn Nghiêm trọng hoặc Lớn
        O->>R: kiểm lại lượt 2 (chỉ phần thay đổi)
    else chỉ còn Nhỏ hoặc Nghi ngờ
        O->>O: tự kiểm, ghi mục "Orchestrator tự kiểm"
    end
    O->>N: danh sách commit
    N-->>O: duyệt commit / push
```

Đọc sơ đồ:

- Bước không có HITL ngay sau (ví dụ bước viết code test, trước lần chạy chính thức) áp "Luật trước lần chạy chính thức" ở mục 4.3 thay cho phiếu HITL.
- Lượt 2 chỉ soát phần đã sửa; không soát lại từ đầu.
- Người duyệt luôn là bước cuối: không có nhánh nào tự commit.

### 4.1 Review sau mỗi bước

- **Trước khi gọi qa-reviewer**: chạy máy kiểm tài liệu của topic; còn lỗi thì trả lại agent của bước đó sửa trước (máy kiểm trước, người soát sau; chốt ở đồ án mẫu 2026-11-29: để AI không lặp lỗi cơ học và mỗi lượt review đỡ tốn).
- Sau **mỗi** bước có sinh testware (phân tích, thiết kế test case, viết code test, chạy và phân loại, bug report): gọi agent `qa-reviewer` với tên bước.
- Sau mỗi vòng của agent sửa test (code đã sửa, nhật ký sửa) cũng gọi qa-reviewer, vì đó là thay đổi code. (Khuyến nghị; K soát QA v0.1, F-07)
- **Không gọi được qa-reviewer** (phiên chưa có `.claude/agents/`, như ở repo kit trước khi copy, hoặc phiên là agent con): phiên chính tự soát theo checklist của bước, ghi `reviews/review-<bước>.md` mở đầu bằng nhãn "tự soát, chưa độc lập"; dòng "Review:" của phiếu HITL ghi "tự soát" để người duyệt biết mức bảo đảm thấp hơn. (Khuyến nghị; soát cụm 8-0 R8-11)
- Kết luận **Phải làm lại**: gọi lại bước đó kèm `reviews/review-<bước>.md` (tối đa 1 lần), rồi review lại.
- Sau lần làm lại mà vẫn **Phải làm lại**: dừng, báo người dùng 3 ý như mục 5 (chỗ còn sai, đã thử gì, phương án), không gọi làm lại lần nữa. (Khuyến nghị; K soát QA v0.1, F-18)
- Kết luận **Cần sửa** hoặc **Đạt**: đưa `reviews/review-<bước>.md` vào thông báo HITL kế tiếp để người duyệt quyết định sửa gì; riêng bước viết code test áp mục 4.3.
- **Vòng bắt buộc trước khi push** (chốt ở đồ án mẫu 2026-11-25): qa-reviewer soát → sửa theo review, điền bảng "Xử lý sau review" → qa-reviewer **kiểm lại lượt 2** (thêm mục `## Kiểm lại lượt 2`) theo mục 4.2, hoặc orchestrator tự kiểm → trình người dùng danh sách commit → người dùng duyệt mới push. Áp dụng cho mọi thay đổi, kể cả việc nhỏ ngoài bước (script, tài liệu agent).

### 4.2 Mức phát hiện và luật lượt 2

Mức phát hiện của review viết bằng chữ (quyết định chủ kit 8). Severity của bug (Critical, High, Medium, Low) là thang khác, giữ nguyên.

| Mức | Nghĩa | Ví dụ khi soát code test Playwright (đồ án mẫu) |
|---|---|---|
| **Nghiêm trọng** | Làm hỏng các bước sau: kết quả chạy hay bug report dựa trên nó sẽ sai | Test bug đã biết có `test.fail()` nhưng fail vì hết giờ, không fail đúng assertion của bug, nên kết quả "fail như mong đợi" là giả (LPW-06) |
| **Lớn** | Nên sửa trước khi đi tiếp; chưa làm sai kết quả ngay nhưng dễ làm sai | Sau khi bấm sang trang giỏ hàng, test chỉ chờ URL, không chờ phần tử riêng của trang đích, nên chập chờn trên CI và có thể đọc nhầm trang cũ (LPW-05) |
| **Nhỏ** | Sửa sau được; không đổi kết quả test | Tên test thiếu tag `@AC-x`, hoặc tên biến khó hiểu |
| **Nghi ngờ** | Chưa kiểm chứng, mức thật chưa biết; phải ghi lý do và cách kiểm. Đây là độ chắc chắn, không phải mức; điểm đã kiểm ghi "Đã kiểm chứng" | Reviewer thấy `getByText('Add')` có thể khớp 2 nút nhưng chưa chạy thử để xem |

**Kết luận của một lượt review** chọn theo bảng dưới, ghi một câu lý do; kết luận quyết vòng làm lại (mục 4.1) nên hai lượt có cùng phát hiện phải ra cùng kết luận. (Khuyến nghị; soát QA v0.1 SQ-E02)

| Kết luận | Khi nào |
|---|---|
| **Phải làm lại** | Đầu ra sai phạm vi hoặc sai test basis (requirement, AC, câu trả lời Q&A đã duyệt); hoặc phát hiện Nghiêm trọng lan ra phần lớn đầu ra, sửa từng chỗ không hết |
| **Cần sửa** | Còn Nghiêm trọng hoặc Lớn, sửa được cục bộ (từng TC, từng test, từng mục) |
| **Đạt** | Chỉ còn Nhỏ; Nghi ngờ đã có cách kiểm và không liên quan oracle, `test.fail()` hay số test đã chạy |

- **Luật lượt 2** (quyết định chủ kit 9): Lượt 2 chỉ chạy khi lượt 1 còn phát hiện Nghiêm trọng hoặc Lớn (biên bản lượt 1 có phát hiện mức đó, kể cả khi đã sửa xong); chỉ còn Nhỏ hoặc Nghi ngờ thì orchestrator tự kiểm từng dòng bảng "Xử lý sau review" với code (đọc lại, chạy kiểm kiểu / test liên quan) rồi ghi `## Orchestrator tự kiểm` vào file review; vẫn trình người dùng trước khi push.
- Nhãn mở đầu của file review: `- **Số phát hiện**: Nghiêm trọng a, Lớn b, Nhỏ c, Nghi ngờ d` ([doc-standard-core.md](doc-standard-core.md) mục 4).

### 4.3 Luật trước lần chạy chính thức

Áp sau khi soát xong bước viết code test, trước lần chạy chính thức:

> Còn Nghiêm trọng hoặc Lớn: sửa xong, qa-reviewer kiểm lại phần đã sửa, rồi mới chạy chính thức. Còn Nghi ngờ: kiểm trước bằng lần chạy thử không ghi vào `qa-runs/` (`npx playwright test -g`), rồi xếp lại thành mức thật và áp luật theo mức đó. Chỉ còn Nhỏ: được chạy chính thức, ghi vào bảng "Xử lý sau review" để sửa sau.

- Nghi ngờ không kiểm nhanh được mà liên quan oracle, `test.fail()` hay số test đã chạy thì coi như Lớn (chặn). Các trường hợp khác được chạy tiếp, nhưng ghi rõ "chưa kiểm" trong bảng "Xử lý sau review" và báo người dùng.
- **Vì sao Lớn cũng phải chặn**: lần chạy chính thức ghi kết quả và evidence vào thư mục kết quả. Chạy khi code còn lỗi Lớn thì phải chạy lại và chụp lại evidence (LC-15, LPW-06).
- Luật này không thay luật lượt 2 ở mục 4.2.
- Topic khác thay `qa-runs/` và lệnh chạy thử bằng thư mục kết quả và lệnh chạy thử của mình.

### 4.4 Soát đủ mà không tốn thừa

Chốt ở đồ án mẫu 2026-11-26:

- Đưa sẵn cho qa-reviewer **kết quả chạy** (file kết quả, số liệu, lỗi đã đọc): reviewer chỉ chạy lại test nào nghi ngờ, không chạy lại cả bộ.
- **Soát sâu theo rủi ro:** kỹ ở test bug đã biết, oracle, điểm đổi trang, phân loại bug; lướt ở test giao diện đơn giản đã pass ổn định.
- **Lượt 2 chỉ soát phần thay đổi** (`git diff`) so với từng phát hiện, không soát lại từ đầu.
- Sửa theo review: nếu agent đã viết còn ngữ cảnh gọn thì gọi lại nó; nếu ngữ cảnh đã phình (nhiều lượt, file lớn) thì **tạo agent mới, chỉ đưa đúng file + danh sách phát hiện** (rẻ hơn). Sửa máy móc theo danh sách rõ ràng dùng model vừa (`sonnet`, mục 1.2).
- Feature rất lớn và cần gấp mới chia nhiều qa-reviewer song song theo màn hình (nhanh 2–3 lần, tốn token 1,5–2 lần).
- **Gộp lượt 2 vào lượt soát kế tiếp**: lượt 2 của một bước (mục 4.2) được làm chung lần gọi qa-reviewer của bước kế tiếp, bớt một lần gọi agent. (Khuyến nghị; H bài học 17)
  - Điều kiện, đủ cả ba: phần sửa không đổi oracle (ngưỡng, expected, AC, số lần chạy, hình tải); cổng của người nằm giữa hai bước đã nhận bảng "Xử lý sau review" của bước trước; chưa có lần chạy chính thức nào dùng phần đã sửa.
  - Biên bản của bước kế tiếp có mục `## Kiểm lại lượt 2 của <bước trước>`; biên bản của bước trước ghi nơi đã kiểm.
  - Lượt 2 gộp còn Nghiêm trọng hay Lớn ở phần đã sửa thì sửa như lượt 2 thường (mục 4.2); file đã qua cổng của người bị đổi thì cổng đó mở lại theo dạng "bổ sung n" của mục 3 (vd `Chốt HITL #1 (bổ sung n)`), người duyệt xem phần đổi trước khi bước kế tiếp đi tiếp.
  - Luật lượt 2 (quyết định chủ kit 9) và luật trước lần chạy chính thức (mục 4.3) giữ nguyên.

## 5. Khi không tái hiện được một phát hiện của qa-reviewer

**Không tự đóng phát hiện.** Quay lại trao đổi với `qa-reviewer` (gửi đúng cách mình đã thử), hai bên chốt giải pháp (agent qa-reviewer, mục trao đổi lại với bên sửa), rồi **báo lại người dùng** trước khi làm tiếp, gồm 3 ý:

1. **Không tái hiện được / không làm được ở điểm nào**: mình đã thử thế nào, khác phát hiện của reviewer ở đâu.
2. **Sau khi trao đổi, chốt thế nào**: kết luận của hai bên (phát hiện đúng / đúng một phần / sai) kèm bằng chứng, và sẽ làm gì.
3. **Phương án đề xuất**: 1–2 phương án, nêu phương án tối ưu (lợi / hại ngắn gọn) để người dùng dễ quyết.

Lý do: reviewer có nghiệp vụ test chuẩn; một kết luận "không tái hiện được" vội vàng có thể bỏ sót bug thật (LC-10: chỉ nghe `console`, thực tế là `pageerror`). Quy tắc tương ứng: C-26.

## 6. Chạy thử, chạy song song

- **Chạy thử không được ghi vào thư mục kết quả chính thức** (chốt ở đồ án mẫu 2026-11-27, sau khi lần chạy thử với server giả của reviewer đè evidence thật, LC-15).
  - Chỉ agent chạy test (lần chạy chính thức) được dùng lệnh ghi kết quả và evidence.
  - Chạy thử, chạy bằng server giả (stub), chạy của reviewer: dùng lệnh chạy riêng, ghi kết quả ra thư mục nháp. Ví dụ (đồ án mẫu): `npx playwright test <spec> -g "<TC>" --reporter=json`.
  - Trước mỗi lần chạy có ghi vào thư mục kết quả: nếu `git status` thấy evidence / kết quả chạy **chưa commit**, sao lưu ra thư mục nháp trước.
  - Trước khi chạy một lệnh, biết rõ nó **ghi vào đâu** (LC-15).
- **Agent viết script chạy thử có giới hạn**: chạy thử test vừa viết trên hệ thống thật để bắt xanh giả trước lượt soát, ra thư mục nháp, số lần có trần và liệt kê trong báo cáo giao việc; cần chạy nhiều hơn thì dừng, orchestrator quyết; lần chạy thử không thay lần chạy chính thức. Quy tắc topic ghi lệnh và trần cụ thể (topic `web-api-playwright`: PW-39). (Khuyến nghị; W bài học 9, 14)
- **Sau lần chạy chính thức không sửa testware khi không có giao việc** (chú thích, trình bày, đổi tên): kết quả gắn với đúng bản code đã chạy (C-05); sửa có giao việc của bước sửa test, đánh dấu bug đi kèm lần chạy lại. Phạm vi băm và lệnh: quy tắc topic (topic `web-api-playwright`: PW-20). (Khuyến nghị; W bài học 17)
- **Mặc định chạy tuần tự từng feature** để đỡ tốn hạn mức (chốt ở đồ án mẫu 2026-11-27, sau khi đồ án mẫu chạm hạn mức chi tiêu giữa chừng). Chỉ chạy song song khi người dùng yêu cầu.
- **Agent chạy song song** (vd 2 feature cùng lúc): mỗi agent dùng **thư mục nháp riêng** (`<scratchpad>/<feature>-<bước>/`), số bug tạm riêng (`BUG-A*`, `BUG-B*`), chỉ sửa file của feature mình; orchestrator chốt các quyết định chung cho cả hai (LC-14: agent của feature sau ghi đè script nháp của feature trước).
- **Trong lúc chờ người duyệt HITL**: chỉ chuẩn bị phần không phụ thuộc câu trả lời (ví dụ khung Page Object, dữ liệu dùng chung), ở thư mục nháp; không ghi vào thư mục code hay kết quả chính thức trước khi cổng đóng.
- **Chi phí token**: làm theo từng chức năng nhỏ, không chạy lại cả pipeline khi không cần.

## 7. Trạng thái và chạy tiếp

- **File trạng thái** (ví dụ (đồ án mẫu): `qa-runs/<feature>/.qa-state.json`): chỉ lưu những thứ **không suy ra được từ file kết quả** (file này không commit):
  ```json
  { "feature": "<feature>", "kit_version": "<vX.Y.Z>", "hitl_pending": null, "heal_counters": {}, "last_run_id": null, "last_error": null }
  ```
  - `hitl_pending`: `"HITL #0"` | `"HITL #1"` | `"HITL #2"` | `"HITL #3"` | `"Test lại"` (cổng của luồng test lại: duyệt bộ hồi quy, chốt `Closed` / `Reopened`; mốc ở mục "Kế hoạch test lại" của `triage.md`) | `null`
  - `heal_counters`: `{ "TC-003": 1 }`
  - `kit_version`: phiên bản kit đồ án đang dùng, để biết đồ án chạy theo luật nào. (Khuyến nghị; nguồn L: `.claude/commands/qa-orchestrator.md` trường `pipeline_version`)
  - `<vX.Y.Z>` điền lúc copy bằng **nhãn phiên bản kit**, tức bản kit thật đã copy; khuôn không ghi cứng một phiên bản vì đồ án mở từ bản kit sau sẽ mang số sai. (Khuyến nghị; W bài học 2)
    - HEAD của repo kit đúng tag `kit-vX.Y.Z` và mọi file nguồn của bảng copy không có thay đổi chưa commit: nhãn là `vX.Y.Z`.
    - Ngược lại: `<phiên bản đang làm>-dev+<sha7>`; phiên bản đang làm đọc ở tiêu đề `## vA.B.C (đang làm)` của `CHANGELOG.md` (chỉ ở kit), `sha7` là commit HEAD của kit.
    - File nguồn có thay đổi chưa commit thì thêm `.dirty` (vd `v0.2.0-dev+1a2b3c4.dirty`) và bản copy vẫn tiếp tục, vì lần chạy thử của chính kit chạy trên cây chưa commit; nhãn `.dirty` cho biết bản kit đó không truy lại được từng byte.
    - `kickoff-copy.mjs` tính nhãn một lần, ghi vào khuôn trạng thái của lệnh điều phối và dòng **Phiên bản kit** của bản đồ `docs/qa-kit/README.md`, rồi in ra; AI chép đúng nhãn đó vào dòng **Phiên bản kit** của `CLAUDE.md` và mục #1 của `docs/ai-log.md` (CK-KICKOFF-07, 12, 13).
    - `check-kit.mjs --project` (K21): bản đồ và lệnh điều phối khác nhau là Lỗi (cả hai do script ghi từ một giá trị); nhãn sai dạng, `CLAUDE.md` hay mục #1 của ai-log khác nhãn là Cảnh báo.
  - Khuôn này trùng từng chữ với khuôn ở lệnh điều phối của topic (ST-14); ở đồ án chỉ khác giá trị `kit_version` đã điền.
- **Trạng thái từng bước** suy ra từ việc file kết quả đã tồn tại hay chưa, không từ file trạng thái; danh sách "có file nào thì bước nào xong" ở `pipeline-<topic>.md` mục "Chạy tiếp" (topic `web-api-playwright`: mục 8.2 "Chạy tiếp"; lệnh điều phối gọi là "bảng chạy tiếp").
- **Mốc cổng HITL #0** ở mọi topic: dòng `Chốt HITL #0` ở `intake.md` (mục 3.2).
- **Mốc cổng nằm trong file có commit**: mỗi cổng HITL để lại một dấu trong file kết quả (topic `web-api-playwright`: dòng `Chốt HITL #1` ở `q-and-a.md`, `status = approved` ở `test-cases.csv`, mục "Quyết định HITL #3" ở `triage.md`). Bảng chạy tiếp đọc các dấu này, nên mất file trạng thái (không commit) thì pipeline vẫn không nhảy qua cổng nào. (Khuyến nghị; soát QA v0.1 SQ-E04)
- `hitl_pending != null` → đang chờ người duyệt HITL đó.
- **Mốc hoàn tất** của một feature là sau review cuối và cổng commit / push, không phải lúc có file RTM: còn review defects, review cuối và người duyệt commit sau RTM. (Khuyến nghị; K soát QA v0.1, F-08)
- **Trước khi nén ngữ cảnh hay chuyển phiên**, orchestrator ghi lại 5 nhóm vào một file của feature, ghi đè mỗi lần, commit cùng bước đang làm; phiên mới đọc file này trước bảng chạy tiếp (topic `web-api-playwright`: `qa-runs/<feature>/session-notes.md`) (Khuyến nghị; ADD-11; ST-15):
  - AC và quyết định đã chốt (trỏ tới `q-and-a.md`); câu hỏi còn mở;
  - bước hiện tại và việc kế tiếp;
  - đường dẫn evidence và kết quả lỗi đang xử lý, kèm commit SHA;
  - file, tài khoản, dữ liệu đang giữ hoặc không được đụng;
  - bỏ log dài và các lần thử sai: chi tiết đã nằm trong file kết quả.
- **Kho tri thức của đồ án** (ví dụ (đồ án mẫu): `knowledge-base/q-and-a-archive.md`): tách hai loại mục (Khuyến nghị; ADD-10 bản QA sửa):
  - quyết định đã chốt ở HITL: không có hạn, chỉ đổi khi người duyệt đổi;
  - hành vi quan sát được của sản phẩm hay môi trường (giới hạn request, thời gian phiên, lịch đặt lại dữ liệu): có ngày kiểm và cách kiểm lại; hạn dùng do đồ án đặt.

## 8. Tạm dừng và chạy lại

Mỗi đồ án ghi tiêu chí cụ thể ở kế hoạch test ([template-test-plan-core.md](template-test-plan-core.md) mục 7); các tiêu chí chung:

**Tiêu chí tạm dừng (suspension)**

- Môi trường không sống (máy chủ trả 503, đang ngủ hoặc không trả lời bước kiểm sức khỏe): lỗi môi trường, dừng chạy, không tính là bug (C-08).
- Hết ngân sách đã đặt (request, lần đăng nhập sai) trong kỳ: dừng nhóm test đó tới kỳ sau; chỉ mở lại khi người dùng đồng ý.
- Dữ liệu của hệ thống dùng chung bị đặt lại giữa lần chạy: test fail kèm ghi chú; nhiều test cùng bị thì dừng cả lần chạy.
- Giao diện đổi lớn (nhiều locator gãy cùng lúc): dừng, quay lại bước khám phá thay vì sửa từng test.
- Chạm hạn mức token AI: dừng ở điểm có file trung gian, không để agent làm dở.

**Tiêu chí chạy lại (resumption)**: điều kiện gây tạm dừng đã hết (môi trường sống, sang kỳ ngân sách mới, hạn mức được cấp lại) và người dùng xác nhận chạy tiếp.

## 9. Hoàn tất đợt test

Mỗi đợt test (một feature hay một nhóm feature) kết thúc bằng hoạt động hoàn tất theo ISTQB CTFL v4.0.1 mục 1.4.1, đầu ra theo mục 1.4.3: báo cáo hoàn tất, việc cần làm để cải tiến, bài học đã ghi, yêu cầu thay đổi. (Khuyến nghị; O ISTQB CTFL v4.0.1; ADD-07)

- Danh sách việc khi hoàn tất và đóng đồ án: [kickoff-checklist-core.md](kickoff-checklist-core.md) mục 7.
- Khung báo cáo hoàn tất: [template-test-completion-report-core.md](template-test-completion-report-core.md).
- Nơi lưu: hoàn tất là việc của cả đợt, nên báo cáo và review của nó nằm ở cấp repo đồ án, không trong thư mục một feature (topic `web-api-playwright`: `docs/test-completion-report-<đợt>.md`, `reviews/review-completion-<đợt>.md`; `<đợt>` là ngày `yyyymmdd` hoặc tên đợt). (Khuyến nghị; soát PM v0.1 SP-11)
- Đưa bài học về kit: [lessons-learned-core.md](lessons-learned-core.md) mục 3.

## 10. Khung bước

Mọi pipeline dùng chung xương sống `[0]` → `[9]`; số chính giữ một nghĩa ở mọi topic để lệnh, agent, tên file review và máy kiểm dùng chung. (K quyết định 24, 30; G-12)

| Bước | Việc | Sau bước |
|---|---|---|
| `[0a]` | Tiếp nhận (agent `intake`, mục 3.2): lần đầu chạy trước copy kit và `[0]`; feature sau chạy ngay trước `[1]` | HITL #0, hoặc gộp vào HITL #1 |
| `[0]` | Dựng dự án, một lần cho repo | Smoke fail được (C-02) |
| `[1]` | Phân tích yêu cầu, câu hỏi, viewpoint | HITL #1 |
| `[2]` | Thiết kế test case, dữ liệu test | HITL #2 |
| `[3]` | Viết code test, cấu hình đo | Luật trước lần chạy chính thức (mục 4.3) |
| `[4]` | Chạy chính thức, phân loại (mục 11) | HITL #3 khi có bug cần duyệt |
| `[5]` | Sửa testware, vòng có giới hạn (mục 12.4) | Chạy lại ở `[4]` |
| `[6]` | Bug report, tái hiện độc lập | Soát cùng `[7]` |
| `[7]` | Báo cáo truy vết (RTM) | Soát |
| `[8]` | Review cuối | Cổng commit / push |
| `[9]` | Hoàn tất đợt test (mục 9) | Người duyệt duyệt báo cáo |

- Topic chỉ thêm bước phụ có hậu tố chữ (`[0b]`, `[4z]`, `[4k]`); nhánh red team đánh `[R1]` → `[R3]`. Không đổi nghĩa số chính, không dùng lại `[0a]`.
- Topic không có việc của một bước chính thì thẻ bước ghi "không áp dụng" kèm lý do, không bỏ số.
- Thẻ bước (agent, đầu vào, đầu ra, dòng "Kiểm tra") ở `pipeline-<topic>.md` mục 4.

## 11. Nhóm nhãn kết quả

Nhóm chung để mọi topic phân loại kết quả cùng một cách; topic ánh xạ nhãn của mình vào nhóm ở `pipeline-<topic>.md` mục 6.1 (topic `web-api-playwright`: `real-bug`, `script-issue`, `env-issue`, `spec-gap`, `flaky`). (Khuyến nghị; K-09)

| Nhóm | Nghĩa | Ai quyết, đi về đâu |
|---|---|---|
| Lỗi sản phẩm | Sản phẩm sai so với test basis | Người duyệt ở HITL #3; bug report ở `[6]` |
| Lỗi testware | Code test, cấu hình đo xử lý sai | Vòng sửa testware (mục 12.4) |
| Lỗi bộ đo | Đáp án, ngưỡng, rubric, expected trái test basis | Luôn là người duyệt (C-48); topic web: đường "expected của TC viết sai" ở mục 3.1 |
| Môi trường | Lỗi không do sản phẩm (hệ thống không sống, máy đo bão hoà) | Tạm dừng theo mục 8 (C-08) |
| Thiếu đặc tả | Sản phẩm làm điều test basis không nói | Câu hỏi mới, người duyệt trả lời như HITL #1 (mục 3.1) |
| Chập chờn | Lúc đạt lúc không, nguyên nhân phía test | Topic quyết có dùng không; không dùng thì lỗi 1/N là bug (C-49) |

## 12. Giao thức điều phối

Lệnh điều phối của mỗi topic (ở kit: `commands/qa-orchestrator-<topic>.md`; ở đồ án: `.claude/commands/qa-orchestrator.md`) làm theo mục này và trích số mục; lệnh chỉ giữ phần riêng của topic (mục 12.7). (K quyết định 24; hướng dẫn PM v0.2 mục 3.2)

### 12.1 Gọi lệnh

```
/qa-orchestrator <feature>                # chạy từ đầu hoặc chạy tiếp
/qa-orchestrator <feature> --from=<bước>  # chạy tiếp từ một bước; tên bước ở lệnh của topic
```

- `<feature>` ứng với thư mục kết quả của feature (topic `web-api-playwright`: `qa-runs/<feature>/`).
- Feature chưa có `intake.md` mang mốc `Chốt HITL #0`: gọi `intake` (`[0a]`) trước, rồi dừng ở HITL #0 hoặc gộp vào HITL #1 theo mục 3.2.
- Người dùng đưa yêu cầu test ngoài lệnh (vd "test màn hình X ở URL Y"): cũng chạy `[0a]` trước, chưa mở trình duyệt, chưa gửi request.

### 12.2 Một bước

1. Gọi agent của bước với file đầu vào ghi ở thẻ bước; chỉ orchestrator gọi agent (mục 2 luật 1).
2. Kiểm đầu ra theo dòng "Kiểm tra" của thẻ bước; thiếu thì trả lại agent.
3. Chạy máy kiểm của topic, rồi gọi qa-reviewer với tên bước (mục 4.1).
4. Bước kết thúc ở cổng: đặt `hitl_pending` (mục 7), gửi phiếu (mục 12.3); bước viết code test: mục 4.3.
5. Đổi quy ước giữa chừng (vd thêm cột): liệt kê file đã tạo bị ảnh hưởng, cập nhật trước cổng kế tiếp.
6. Đổi lệnh điều phối hay file agent: cập nhật `pipeline-<topic>.md` trong cùng commit (C-31).

### 12.3 Phiếu HITL và ghi quyết định

```
HITL #<n>: <bước> đã xong.
Review: <kết luận + số phát hiện trong reviews/review-<bước>.md>
Cần quyết: <từng mục, mỗi mục kèm Đề xuất>
Trả lời trong chat hoặc sửa file, rồi gõ: "HITL #<n> done" | "HITL #<n> approved" | "HITL #<n> feedback: <ý kiến>"
```

- Lệnh của topic thêm dòng riêng của cổng (bảng tóm tắt TC, danh sách bug, mục RoE…); phiếu tóm tắt qua qa-reviewer đối chiếu trước khi gửi (mục 3).
- Câu trả lời ngắn: xác nhận trả lời cho câu nào (C-18); ghi vào file gốc của cổng, ghi mốc cổng có commit (mục 7), rồi đặt `hitl_pending = null`.
- Cổng được ủy quyền cho agent: thêm một dòng vào bảng "Cổng ủy quyền" của `q-and-a.md`; dòng mốc chỉ trỏ bảng (mục 3 ý "Ủy quyền cổng").
- Feedback: gọi lại agent của bước kèm ý kiến, soát lại theo mục 4.1.
- Duyệt một phần: hỏi lại từng mục còn lại (bác kèm nguyên nhân, hoãn kèm lý do); không đặt `hitl_pending = null` khi còn mục chưa có quyết định. (Khuyến nghị; SQ-E05)

### 12.4 Vòng sửa testware

- Mỗi mục (TC, kịch bản) có bộ đếm ở `heal_counters`; tối đa 2 vòng sửa mỗi mục. Quá 2 vòng: gắn nhãn cần sửa tay (topic web: `needs-manual-fix`), không tính Passed, đưa vào "Cần người dùng quyết" (C-27) kèm đề xuất.
- Agent sửa thấy sản phẩm sai thì chuyển mục đó sang nhóm lỗi sản phẩm (mục 11); không sửa expected (luật vận hành 5, C-48).
- Mỗi vòng sửa qua qa-reviewer như một bước; chạy lại chỉ các mục đã sửa, rồi chạy lại phần mà kết quả hết hiệu lực vì code đổi (C-05).
- Topic không có agent sửa riêng thì trả lỗi testware về agent viết code, cùng giới hạn 2 vòng.

### 12.5 Chạy tiếp

- Bảng chạy tiếp ở `pipeline-<topic>.md` mục 8.2: đọc từ trên xuống, dòng đầu tiên khớp quyết định việc tiếp theo; không dòng nào cho bỏ qua review hay cổng. Lệnh của topic trỏ bảng này.
- Hai dòng đầu của mọi bảng: `hitl_pending != null` → nhắc người duyệt cổng đó; chưa có `intake.md` mang mốc `Chốt HITL #0` → `[0a]`.
- Trạng thái bước suy ra từ file kết quả và mốc cổng có commit (mục 7); phiên mới đọc ghi chú phiên trước bảng chạy tiếp.

### 12.6 Báo tiến độ, dừng ngoài cổng

- Báo tiến độ 4 phần (C-27); trở ngại, rủi ro mới nêu ở "Cần người dùng quyết" (C-28).
- Ngoài các cổng, chỉ dừng khi: cần cài thêm (C-44); smoke bước `[0]` fail; gặp host ngoài danh sách đích (C-47); làm lại một lần vẫn "Phải làm lại" (mục 4.1); không tái hiện được một phát hiện (mục 5); chạm tiêu chí tạm dừng (mục 8).
- Hai file nói khác nhau: thứ tự hiệu lực ở `rules-core.md` mục 1.

### 12.7 Lệnh của topic giữ gì

- Mở đầu (Dùng khi, Pipeline, Khi lệch), cách dùng, bảng bước trỏ thẻ bước của pipeline (không chép), cổng riêng của topic, lệnh máy kiểm, lệnh chạy chính thức và chạy thử, nhãn kết quả của topic.
- Không chép mục 3 → 9, 12 của file này; trích bằng số mục. Thân bài tối đa khoảng 150 dòng (kiểm ở repo kit). (Khuyến nghị; hướng dẫn PM v0.2 mục 3.2)

## Nguồn

- Mục 1: vai và RACI từ nguồn P: `docs/ke-hoach-kiem-thu.md` mục 9 (tên người thay bằng "người duyệt", tên agent theo kho v0.1); sơ đồ mới theo quy ước sơ đồ của nguồn P: `docs/ai-agent-workflow.md` mục 2; gợi ý model từ L `CLAUDE.md` mục "Models được dùng" (đổi số phiên bản thành bí danh) và nguồn P: `.claude/commands/qa-orchestrator.md`.
- Mục 2: nguồn P: `docs/ai-agent-workflow.md` mục 5 (9 luật, commit `867d71c`), nguyên văn trừ lệnh của đồ án mẫu đổi thành ví dụ và link bài học đổi thành mã `LC-` / `LPW-`; L `CLAUDE.md` mục "Nguyên tắc cốt lõi" (giao tiếp qua file) gộp vào luật 1.
- Mục 3: nguồn P: `docs/ai-agent-workflow.md` mục 4 (bảng cụ thể chuyển sang `pipeline-<topic>.md`); lý do HITL #2, #3 từ nguồn L: `.claude/commands/qa-orchestrator.md` mục "HITL #2", "HITL #3"; mục 3.1 theo quyết định chủ kit 11 và soát QA F-06.
- Mục 4: nguồn P: `.claude/commands/qa-orchestrator.md` mục "Review sau mỗi bước", nguyên văn trừ ký hiệu mức đổi thành chữ (quyết định chủ kit 8, 9, 10); bảng mức theo nguồn P: `.claude/agents/qa-reviewer.md` mục 7, ví dụ theo hướng dẫn hợp nhất của PM.
- Mục 5: nguồn P: `.claude/commands/qa-orchestrator.md` mục "Khi không tái hiện được / không làm được một phát hiện của qa-reviewer", nguyên văn.
- Mục 6, 7: nguồn P: `.claude/commands/qa-orchestrator.md` mục "Review sau mỗi bước", "State", "Resume"; L `CLAUDE.md` ("Phase status suy từ sự tồn tại của artifact"); L `MyHanhThem/yeu-cau-build-he-thong-qa.md` mục 8 ý 7 (chuẩn bị trong lúc chờ HITL, giới hạn ở thư mục nháp theo soát QA); nguồn P: `docs/ke-hoach-kiem-thu.md` mục 11 (chi phí token).
- Mục 8: nguồn P: `docs/ke-hoach-kiem-thu.md` mục 7 "Tiêu chí tạm dừng", "Tiêu chí chạy lại", viết chung (giá trị của đồ án mẫu ở `template-test-plan-core.md`).
- Mục 9: O ISTQB CTFL v4.0.1 mục 1.4.1, 1.4.3 (https://www.istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf), đã đọc trong đợt soát QA.
- Sửa sau soát v0.1: nhãn "Khi lệch" theo thứ tự hiệu lực ở `rules-core.md` mục 1 (ST-13); soát TC sửa expected (SQ-E03); bảng tiêu chí kết luận review (SQ-E02); khuôn JSON có `kit_version`, mốc cổng có commit, nơi ghi trước khi nén ngữ cảnh (ST-14, SQ-E04, ST-15); nơi lưu hoàn tất (SP-11).
- Sửa sau soát v0.1 lượt 2: giá trị `"Test lại"` của `hitl_pending` (R2-08); mục 3.1 thêm bước soát trước khi chạy lại (ST-30); mục 4.2 trích quyết định bằng số, nói rõ chữ "còn" (ST-28, ST-29).
- Sửa ở v0.2 (cụm 8-0): HITL #0 và mục 3.2 theo quyết định chủ kit 30, 32 và đề xuất tiếp nhận của PM (bản lưu `reviews/proposal-intake-v0.2-pm.md`, chỉ ở kit); câu "ít nhất bốn cổng, topic được thêm, không bỏ" thay câu P "ba cổng HITL" (K-08, G-05, quyết định 30); vai `intake` ở mục 1.1.
- Mục 10: khung bước G-12 (bản gộp hướng dẫn v0.2), quyết định chủ kit 24. Mục 11: K-09 (hướng dẫn QA v0.2 mục 2.4).
- Mục 12: nguồn P: `.claude/commands/qa-orchestrator.md` (`867d71c`) mục "HITL #1", "HITL #2", "HITL #3", "Vòng lặp healer", "Resume", "Bước 3" (đổi quy ước giữa chừng), viết chung cho mọi topic; luật vòng review, chạy thử, trạng thái vẫn ở mục 4 → 7; cách chia lệnh theo hướng dẫn PM v0.2 mục 3.2.
- Bỏ so với bản gom: chế độ bỏ qua HITL #2 ("approve-all", L `CLAUDE.md`), xem sổ xung đột ở [sources-core.md](sources-core.md) mục 3.
- Mục 3.2 ý "Phạm vi" của ngân sách khám phá: bài học của đồ án đầu tiên dựng từ kit (nguồn W, [sources-core.md](sources-core.md) mục 2.8).
- Mục 3 ý "Ủy quyền cổng", mục 7 ô `<vX.Y.Z>` của `kit_version`: bài học 18, 2 của đồ án đầu tiên dựng từ kit (nguồn W, [sources-core.md](sources-core.md) mục 2.8).
- Tên cổng riêng của topic trong bảng "Cổng ủy quyền" (mục 3), gộp lượt 2 vào lượt soát kế tiếp (mục 4.4): bài học của đồ án hiệu năng đầu tiên (nguồn H, [sources-core.md](sources-core.md) mục 2.12), hiệu lực Khuyến nghị.
