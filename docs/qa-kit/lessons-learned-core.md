# Bài học chung (lessons-learned-core)

Các sự cố đã xảy ra ở đồ án thật mà bài học đúng với mọi kiểu test, giữ nguyên văn nhật ký gốc, mỗi sự cố một mã `LC-nn`.

- **Số mục**: 26 (`LC-01` → `LC-26`), theo ngày xảy ra
- **Phân loại**: còn đúng khi không dùng công cụ của topic thì vào đây; còn lại vào `lessons-learned-<topic>.md`
- **Dùng khi**: qa-reviewer đọc cột "Lần sau soi chỗ nào" trước mỗi lượt review
- **Nguồn**: P ai-log, bảng L1–L21; B, H ai-log

## Quy ước

- Thứ tự theo ngày xảy ra; mục chỉ có ở bảng bài học của qa-reviewer ghi "không ghi" ở cột Ngày.
- Agent đọc file này trước khi làm bước của mình; topic `web-api-playwright` có thêm bài học mã `LPW-nn`.
- Chỉ ghi sự cố đã xảy ra ở đồ án thật. Thực hành từ nguồn ngoài (chưa xảy ra) vào quy tắc hoặc checklist, không vào file này.
- Một sự cố một mã: mục ai-log và dòng L của qa-reviewer nói cùng một sự cố thì gộp, dòng **Nguồn** ghi đủ cả hai mã gốc.
- Cột "AI đóng góp", "Kiểm soát của người" giữ như nhật ký gốc; mục chỉ có ở bảng của qa-reviewer ghi "–" hoặc "(không ghi)".
- Tên riêng của đồ án mẫu (SauceDemo, Restful Booker, `BUG-xx`, `TC-xxx`, ngày chốt quyết định) giữ nguyên: đó là bằng chứng bài học đã qua thực tế.
- Bài học từ đồ án thứ hai (nguồn B, đồ án chatbot, chưa đóng) theo cùng khuôn; sự cố lặp bài học đã có thì không cấp mã mới, ghi dòng **Lặp lại** ở mã cũ (LC-17; LPW-15 ở file của topic `web-api-playwright`).
- Mỗi chi tiết có dòng **Quy tắc liên quan** trỏ mã quy tắc sinh ra từ sự cố; "chưa" là bài học chưa thành quy tắc. Quy tắc chưa có mã (luật vận hành của `pipeline-principles-core.md` mục 2, mục của `doc-standard-core.md`) trích như lời dặn: tên file + mục, vd "luật vận hành 2", "`doc-standard-core.md` mục 12". (soát PM v0.1 SP-08)

## 1. Tổng hợp

| Mã | Ngày | Việc | AI đóng góp | Sai sót / rủi ro phát hiện | Kiểm soát của người | Lần sau soi chỗ nào |
|---|---|---|---|---|---|---|
| LC-01 | 2026-11-24 | Thiết kế pipeline AI agent | Đề xuất ghép pipeline v1 với 3 agent của Playwright | Bản ghép đầu tiên **trùng vai và lệch định dạng** | Yêu cầu AI cân nhắc lại hiệu quả, chọn phương án ghép có chọn lọc | Phương án AI đề xuất (ghép agent, công cụ): hỏi lại "phương án này có hiệu quả không?" trước khi chốt |
| LC-02 | 2026-11-24 | Tối ưu CI | Phân tích thời gian từng bước, đề xuất cache | **Kết luận vội từ một lần đo**: lần sau bước apt mất 5,5 phút | Ghi nhận, để Bài 10 đo nhiều lần rồi mới chốt số liệu | Số liệu thời gian: đã đo mấy lần, đo đúng bước nào (C-07) |
| LC-03 | 2026-11-24 | Review sau bước test-design | Review lại toàn bộ theo vai QC Lead + ISTQB | AI **tự bỏ sót** ở bước trước: lỗ hổng cookie, 4 viewpoint, 2 file câu hỏi trùng, ghi sai kỹ thuật BVA | Người yêu cầu thêm bước review sau mỗi bước, tạo agent `qa-reviewer` | Luồng chuyển trạng thái và bảo mật của từng bước; review có checklist sau mỗi bước |
| LC-04 | 2026-11-24 | Bug report SD-101 | Viết BUG-01, tạo RTM | Bug chỉ mô tả **một chiều**; RTM tính test **skip** là đạt | Reviewer thử chiều ngược lại; sửa TC-028 kiểm 2 chiều; thử làm sai dữ liệu để RTM báo | Mọi bug: thử chiều ngược lại, trang khác, tài khoản khác (C-06) · Đối chiếu RTM với các lần chạy được dùng; bug chỉ lấy từ câu đầu của `notes` (C-03, C-05) |
| LC-05 | không ghi (SD-101) | Đo thời gian SD-101 TC-006 | – | Kết luận thời gian dựa trên **cả test** thay vì **một bước** (SD-101 TC-006) | (không ghi) | Đo đúng bước đang nói tới |
| LC-06 | không ghi | Điền bảng "Xử lý sau review" | – | Bảng "Xử lý sau review" ghi ✅ cho việc mới sửa một phần | (không ghi) | Kiểm từng chỗ liên quan trước khi ghi ✅ |
| LC-07 | không ghi | Viết file review | – | File review chứa tên máy | (không ghi) | Quét thông tin cá nhân trước khi nộp |
| LC-08 | không ghi (SD-102) | Thử biến thể bug SD-102 BUG-11 | – | Bug của một thao tác chỉ được thử ở trang đã thấy lỗi, bỏ sót trang khác có cùng thao tác (SD-102 BUG-11 có cả ở trang giỏ) | (không ghi) | Liệt kê **mọi trang** có thao tác đó (link tên, nút Add / Remove…) rồi thử từng trang |
| LC-09 | không ghi (SD-102) | Thử biến thể bug SD-102 BUG-07 | – | Bug lộ dữ liệu chỉ được thử chiều **đọc** (SD-102 BUG-07) | (không ghi) | Thử cả chiều **ghi**: người sau sửa / xóa được dữ liệu của người trước không; và chiều ngược lại |
| LC-10 | 2026-11-25 | Kiểm lại phát hiện của reviewer | Thử tái hiện lỗi console của `error_user` | AI kết luận vội "không tái hiện được" vì chỉ nghe sự kiện `console`, trong khi lỗi là `pageerror` | Người dùng yêu cầu trao đổi lại với reviewer; reviewer kiểm 3 lần, AI kiểm lại: đúng là `pageerror` | Kết luận "không tái hiện được": đã thử cách nào, cách đó có thể bỏ sót gì (C-26) |
| LC-11 | 2026-11-25 | Bug report SD-102 (BUG-21) | Báo lỗi console của `error_user` ở trang chi tiết | AI ghi "giao diện vẫn đúng", chấm Low; thực tế **mất mô tả sản phẩm**. Cũng gọi ảnh do script chụp là "tái hiện bằng tay" | Review cuối so với `standard_user` phát hiện; người dùng nâng Medium; TC-046 kiểm thêm mô tả; đổi tên "tái hiện độc lập", lưu script trong repo | Mọi kết luận về giao diện phải **so từng trường AC liệt kê** với tài khoản chuẩn (ảnh cạnh nhau); test dương tính kiểm đủ các trường đó |
| LC-12 | 2026-11-25 | Điền bảng "Xử lý sau review" bằng script | Viết script Node sửa file review | Regex sai làm chữ chèn vào dòng tiêu đề, bảng vẫn trống, script vẫn in "ok"; AI **đổ lỗi nhầm cho reviewer** | AI đọc lại file sau khi chạy script; đính chính nguyên nhân trong 2 file review | Sửa file bằng script: đọc lại file ngay sau khi chạy; kiểm phần việc của mình trước khi kết luận lỗi ở bên khác |
| LC-13 | không ghi (SD-103) | Phân tích tổng tiền SD-103 | – | Chọn tay vài trường hợp khi không gian kết hợp nhỏ (SD-103: lỗi định dạng tiền chỉ lộ ở 20/63 kiểu giỏ, bản phân tích đầu bỏ sót với `standard_user`) | (không ghi) | Không gian nhỏ (vd 63 kiểu giỏ, 6 tài khoản) thì **thử hết** bằng script; chỉ chọn đại diện khi quá lớn |
| LC-14 | 2026-11-26 → 27 | Điều phối agent Bài 10 | Chạy 2 feature song song, tự tóm tắt phiếu HITL | Agent RB-102 **ghi đè script nháp** của RB-101; Bài 10 chạm hạn mức chi tiêu giữa chừng; phiếu HITL do orchestrator tóm tắt có thể sót câu / ý con hoặc lệch đề xuất so với `q-and-a.md` | Đã chốt: mặc định chạy tuần tự, song song thì mỗi agent một thư mục nháp + số bug tạm riêng; phiếu HITL tóm tắt phải qua qa-reviewer (`qa-orchestrator.md`) | Chạy song song: thư mục nháp và số bug tạm riêng; phiếu HITL tóm tắt đã qua qa-reviewer đối chiếu với `q-and-a.md` |
| LC-15 | 2026-11-27 | Review code test API RB-101 | Cho reviewer chạy thử với server giả (stub) | Lần chạy thử **đè evidence thật chưa commit** của TC-004; thêm bộ đếm đăng nhập sai theo ngày nhưng **không ghi bù** lần chạy trước đó, luật bị hở trong ngày | qa-reviewer phát hiện chỗ hở bộ đếm; không commit evidence hỏng, chạy lại toàn bộ RB-101 ở ngày UTC mới; ghi bù bộ đếm; luật mới: chạy thử không ghi vào `qa-runs/` | Trước khi chạy: lệnh có ghi vào `qa-runs/` không? Chạy thử chỉ dùng `npx playwright test -g`, kết quả ra thư mục nháp |
| LC-16 | 2026-11-28 | Mong đợi TC-038 / BUG-48 | Viết TC và bug report "tham số lọc không hợp lệ → 400" | Mong đợi **hẹp hơn** câu trả lời đã duyệt Q7 (f) ("400 hoặc `[]`, không bao giờ trả toàn bộ, không 5xx"): dev sửa đúng bằng `200 []` thì TC-038 vẫn đỏ | qa-reviewer so với Q&A nguyên văn (review-defects D1); đã chốt: TC-038 nhận 400 hoặc `200 []`; bài học L20 | so mong đợi với câu trả lời Q&A **nguyên văn**, không tóm tắt |
| LC-17 | 2026-11-29 | Ghi tài liệu bằng script Node (xử lý review cuối Bài 10, Bài 11) | Sửa hàng loạt chỗ trong tài liệu, điền bảng "Xử lý sau review" | Ký hiệu `\n` / `\r` thành xuống dòng thật (dòng bảng ai-log #19 bị cắt); regex trong chuỗi mất `\` nên chèn chữ lên **đầu** file `review-final.md`; tên bước có dấu `:` làm hỏng YAML của workflow | qa-reviewer bắt lỗi #19; orchestrator đọc lại sau khi ghi, gỡ phần chèn, điền lại bằng Edit; kiểm YAML bằng thư viện trước khi push; bài học L21 (`qa-reviewer.md`) | Chữ có `\n`, `\r`, `\|` ghi bằng Edit, **đọc lại** sau khi ghi; review tài liệu: tìm dòng bảng bị cắt và số dấu `` ` `` lẻ |
| LC-18 | 2026-11-29 | Cài ESLint (Bài 11) | Chọn gói, viết `eslint.config.mjs` 13 luật kèm lý do | Lệnh cài đầu tiên lấy bản **mới nhất** (chưa đủ 2 tuần); hạ xuống bản cũ hơn thì `npm audit` báo lỗ hổng mức trung bình (minimatch, qua `typescript-eslint` 8.72.2) | Orchestrator so 2 rủi ro, chọn `typescript-eslint` 8.74.0 (ngoại lệ có ghi lý do, `npm audit` 0 lỗ hổng); `eslint` 10.15.0 và plugin 2.12.2 giữ quy tắc ≥ 2 tuần (bài 11 của đồ án mẫu) | Chọn phiên bản gói: tuổi bản phát hành và lỗ hổng đã biết; ngoại lệ phải ghi lý do (C-43) |
| LC-19 | 2026-12-03 | Chấm severity / priority của 64 bug report | Đề xuất severity / priority cho từng bug (bug-reporter, Bài 4 → 10) | **Priority gần như chép từ severity** (61/64 report theo cặp High → P1, Medium → P2, Low → P3); mỗi feature một quy tắc priority riêng; BUG-29 sai tổng tiền chỉ High trong khi BUG-14 sai giá là Critical; BUG-35 có đơn trùng có tiền mà P2 | Review QC lead phát hiện; chủ dự án duyệt quyết định B1: BUG-29 → Critical, BUG-35 → P1, một bộ tiêu chí P1 / P2 / P3 chung; 10 report đổi priority, nay 13/64 khác cặp mặc định; 2026-12-04 QA quyết theo uỷ quyền: BUG-02 → Critical, BUG-40 giữ Medium | Cặp severity / priority: đếm số report khác cặp mặc định; priority theo bảng tiêu chí viết sẵn (C-16) |
| LC-20 | 2026-12-08 | Lấy danh sách OWASP LLM 2026 (đồ án chatbot) | Đọc trang chính thức, lập `docs/owasp-llm-2026.md` | Hai đường dẫn trong quy trình không chứa danh sách; dễ điền từ trí nhớ bản 2025 | Chỉ ghi tên nguyên văn từ trang danh sách 2026; điểm chưa xác nhận (LLM08 thay mục nào của 2025) ghi rõ là chưa xác nhận | Mã chuẩn ngoài: có năm hay phiên bản, lấy từ trang chính thức, ghi ngày đọc (`doc-standard-core.md` mục 8) |
| LC-21 | 2026-12-08 | Agent `product-owner` làm lại G0 lần 2 (đồ án chatbot) | Sửa 3 file theo 29 việc | Phiên làm việc đứt giữa chừng, agent dừng trước khi ghi file, mất toàn bộ công | Chạy lại, yêu cầu ghi từng file ngay khi sửa xong | Giao agent sửa nhiều file: ghi từng file ngay khi xong, không dồn tới cuối |
| LC-22 | 2026-12-08 | Đo độ trễ model (đồ án chatbot) | Lần thử đầu đo 1 câu ngắn không ngữ cảnh: khoảng 4,2 giây | **Con số không đại diện**: prompt cỡ thật mất 55,8 giây, gấp khoảng 13 lần (chi tiết LC-22) | `project-manager` bắt; viết script đo với prompt cỡ thật | Đầu vào của phép đo có cỡ thật không; số dùng để lập lịch phải đo trên kịch bản thật (C-07) |
| LC-23 | 2026-12-08 | Đo độ trễ để đóng một điều kiện (đồ án chatbot) | Đo lượt có tool và nhiều lượt, báo p50 15,0 và 10,5 giây | Mọi lần đo gửi cùng một prompt nên **bộ nhớ đệm** làm số đẹp; số thật gấp khoảng 4–7 lần (chi tiết LC-23) | `qa-reviewer` nghi ngờ; thêm mã ngẫu nhiên đầu prompt, in thời gian xử lý prompt | Có bộ nhớ đệm nào làm số đo lạc quan; chứng minh bằng số (C-07) |
| LC-24 | 2026-12-08 | Báo tiến độ, liệt kê 7 mặc định của một điều kiện cho người dùng (đồ án chatbot) | Tóm tắt các mặc định từ hồ sơ cổng | **Tóm tắt theo trí nhớ** ghi sai một mặc định, lỗi lặp ở nhiều lần báo (chi tiết LC-24) | Kiểm lại bằng grep hồ sơ gốc, báo đính chính | Tóm tắt quyết định, mặc định: trích từ hồ sơ gốc, không viết lại theo trí nhớ (C-10) |
| LC-25 | 2026-12-23 | Tiếp nhận `[0a]` của đồ án hiệu năng, trước khi copy kit | Ghi `intake.md`, nguồn trỏ tài liệu của kit | Phiếu trỏ commit của kit và `AGENTS.md` của kit: file không có ở đồ án, trái "đồ án tự chứa đủ" (chi tiết LC-25) | Lượt soát bước tiếp nhận chấm Lớn; đổi nguồn sang tên file ở `docs/qa-kit/` | Nguồn của file viết trước khi copy kit: tên file sẽ có trong đồ án, không commit hay file chỉ ở kit (`template-intake-core.md` ý 10) |
| LC-26 | 2026-12-23 | Quét bí mật trước cổng commit (đồ án hiệu năng) | Chạy Gitleaks chế độ `git` và `dir` | Hai dòng dữ liệu test của code mẫu bị báo là khoá: cảnh báo giả lặp ở mọi đồ án copy code mẫu (chi tiết LC-26) | Xác minh là dữ liệu test, ghi `.gitleaksignore` kèm lý do; kit sửa dữ liệu test | Dữ liệu test giống bí mật trong code mẫu: dựng lúc chạy; máy kiểm của kit báo chuỗi giống khoá (C-39) |

## 2. Chi tiết

### LC-01. Thiết kế pipeline: không ghép máy móc

- **Bối cảnh**: có 2 bộ agent: pipeline QA của repo v1 (5 agent, 3 HITL, RTM) và 3 agent có sẵn của Playwright (planner, generator, healer).
- **AI đề xuất lần đầu**: ghép cả hai thành 7 bước.
- **Vấn đề**: khi được yêu cầu cân nhắc lại, AI chỉ ra `generator` chỉ đọc kế hoạch dạng Markdown của `planner`, không đọc `test-cases.csv`. `planner` trùng vai với `test-design`. `healer` của Playwright tự `test.fixme()` nên giẫm lên bước phân loại lỗi.
- **Quyết định**: giữ khung QA của v1, chỉ lấy **công cụ** Playwright MCP gắn vào các agent cần trình duyệt.
- **Bài học**: hỏi AI "phương án này có hiệu quả không?" thường lộ ra vấn đề mà lần trả lời đầu bỏ qua.
- **Quy tắc liên quan**: chưa
- **Nguồn**: P ai-log #1

### LC-02. Kết luận vội từ một lần đo thời gian CI

- **Việc**: Tối ưu CI
- **AI đóng góp**: Phân tích thời gian từng bước, đề xuất cache
- **Sai sót / rủi ro phát hiện**: **Kết luận vội từ một lần đo**: lần sau bước apt mất 5,5 phút
- **Kiểm soát của người**: Ghi nhận, để Bài 10 đo nhiều lần rồi mới chốt số liệu
- **Ghi chú**: nhật ký gốc chỉ có dòng tổng hợp, không có phần chi tiết.
- **Quy tắc liên quan**: C-07
- **Nguồn**: P ai-log #3

### LC-03. AI bỏ sót ở bước trước, chỉ lộ ra khi review lại

- **Chuyện xảy ra**: sau khi chốt HITL #1, người duyệt yêu cầu review lại toàn bộ theo góc nhìn QC Lead. AI phát hiện chính nó đã bỏ sót: **tự tạo cookie là vượt qua được đăng nhập** (lỗi bảo mật, vi phạm AC-6), 4 viewpoint (đăng nhập lại, thử lại sau lỗi, tải lại trang, trang có tham số URL), 2 file câu hỏi trùng nhau, và ghi sai kỹ thuật "BVA" cho TC không có biên.
- **Xử lý**: bổ sung viewpoint, test case, phiếu Q&A gộp, `known-issues.md`. Thêm agent `qa-reviewer` chạy **sau mỗi bước, trước HITL**.
- **Bài học**: AI làm một lượt thường **thiếu chiều sâu ở các luồng chuyển trạng thái và bảo mật**. Một vòng review riêng, có checklist, bắt được nhiều hơn hẳn.
- **Quy tắc liên quan**: C-19; vòng review sau mỗi bước ở `pipeline-principles-core.md` mục 4
- **Nguồn**: P ai-log #6

### LC-04. Bug report chỉ mô tả một chiều của bug

- **Chuyện xảy ra**: AI viết BUG-01 là "thiếu Password thì ô Username cũng bị tô đỏ". qa-reviewer thử chiều ngược lại (thiếu Username) và thấy **ô Password cũng bị tô đỏ**. Nếu dev chỉ sửa một chiều, TC-028 sẽ pass dù bug vẫn còn. Reviewer cũng bắt được lỗi trong script RTM: TC bị **skip** vẫn được tính là AC "Đạt", tức là RTM có thể che việc dùng `test.skip` để giấu bug.
- **Xử lý**: tái hiện lại cả 2 chiều, lưu ảnh vào `manual/`, viết lại BUG-01. Người duyệt chọn sửa TC-028 để kiểm tra **cả 2 chiều** thay vì thêm TC mới, evidence chụp lại cả 2 chiều. Sửa script RTM: skip / flaky / chưa chạy thì AC hiện "Cần xem lại", có cảnh báo khi số TC lệch. Kiểm chứng bằng cách cố tình làm sai dữ liệu chạy (skip 1 TC, xóa 1 TC) và xem RTM có báo không.
- **Bài học**: tìm thấy bug thì **thử các biến thể** (chiều ngược lại, dữ liệu khác, trang khác) trước khi viết report. Báo cáo tổng hợp cũng phải "có thể fail": thử làm sai đầu vào xem nó có báo không.
- **Lỗi đã lọt (L1 của qa-reviewer)**: Bug chỉ được test **một chiều** (SD-101 BUG-01)
- **Lỗi đã lọt (L7 của qa-reviewer)**: RTM tính test skip là pass; RTM dùng lần chạy cũ; RTM gắn bug từ mọi BUG id trong ghi chú
- **Quy tắc liên quan**: C-03, C-05, C-06
- **Nguồn**: P ai-log #8; P qa-reviewer L1, L7

### LC-05. Kết luận thời gian dựa trên cả test thay vì một bước

- **Lỗi đã lọt (L6 của qa-reviewer)**: Kết luận thời gian dựa trên **cả test** thay vì **một bước** (SD-101 TC-006)
- **Quy tắc liên quan**: C-07
- **Nguồn**: P qa-reviewer L6

### LC-06. Ghi ✅ cho việc mới sửa một phần

- **Lỗi đã lọt (L8 của qa-reviewer)**: Bảng "Xử lý sau review" ghi ✅ cho việc mới sửa một phần
- **Quy tắc liên quan**: C-24
- **Nguồn**: P qa-reviewer L8

### LC-07. File review chứa tên máy

- **Lỗi đã lọt (L9 của qa-reviewer)**: File review chứa tên máy
- **Quy tắc liên quan**: C-39
- **Nguồn**: P qa-reviewer L9

### LC-08. Bug chỉ thử ở trang đã thấy lỗi

- **Lỗi đã lọt (L10 của qa-reviewer)**: Bug của một thao tác chỉ được thử ở trang đã thấy lỗi, bỏ sót trang khác có cùng thao tác (SD-102 BUG-11 có cả ở trang giỏ)
- **Quy tắc liên quan**: C-06
- **Nguồn**: P qa-reviewer L10

### LC-09. Bug lộ dữ liệu chỉ thử chiều đọc

- **Lỗi đã lọt (L11 của qa-reviewer)**: Bug lộ dữ liệu chỉ được thử chiều **đọc** (SD-102 BUG-07)
- **Quy tắc liên quan**: C-06
- **Nguồn**: P qa-reviewer L11

### LC-10. Kết luận "không tái hiện được" vì nghe nhầm loại sự kiện

- **Chuyện xảy ra**: review đề xuất ghi lại câu lỗi `Failed to add item to the cart.` của `error_user`. AI thử bằng `page.on('console')`, không thấy, nên ghi "không tái hiện được, không làm".
- **Kiểm soát**: người dùng không chấp nhận ngay, yêu cầu trao đổi lại với qa-reviewer. Reviewer kiểm 24 tình huống × 3 lần: lỗi có thật, nhưng là **lỗi JavaScript không được bắt** (`pageerror`), không phải thông báo console. DevTools in cả hai loại ở tab Console nên khi xem bằng tay rất dễ nhầm.
- **Xử lý**: thêm MSG-05, MSG-06; TC-019 ghi lại `pageerror` làm bằng chứng; sửa O-23, BUG-13 cho đúng loại lỗi.
- **Bài học**: "không tái hiện được" là một kết luận cần bằng chứng như mọi kết luận khác: ghi rõ đã thử **cách nào**, và nghĩ xem cách thử đó có thể bỏ sót gì.
- **Quy tắc liên quan**: C-26
- **Nguồn**: P ai-log #12

### LC-11. "Giao diện vẫn đúng" mà chưa so với tài khoản chuẩn

- **Chuyện xảy ra**: review bug report thấy `error_user` có lỗi console khi mở trang chi tiết. AI tách thành BUG-21, ghi "lỗi ngầm, giao diện vẫn đúng" nên đề xuất Low. Review cuối đặt ảnh cạnh `standard_user`: trang chi tiết của `error_user` **không có phần mô tả** ở cả 6 sản phẩm, vi phạm AC-5. Chính ảnh tái hiện của AI đã cho thấy điều này nhưng không ai so.
- **Lỗi kéo theo**: test dương tính TC-032 chỉ kiểm URL và tên ở trang chi tiết nên vẫn pass (bỏ sót, false negative).
- **Xử lý**: người dùng nâng BUG-21 lên Medium; TC-046 kiểm mô tả, giá, lỗi console, request báo lỗi; hàm kiểm trang chi tiết kiểm mặc định cả mô tả, giá; thêm bài học L12 cho qa-reviewer.
- **Cùng đợt**: ảnh "tái hiện bằng tay" thật ra do một script chưa lưu chụp. Đổi tên thành "tái hiện độc lập", lưu script vào `tests/repro/`, ai cũng chạy lại được (`npm run repro -- <feature>`).
- **Bài học**: kết luận về giao diện phải dựa trên **so sánh với chuẩn**, từng trường mà AC liệt kê. Gọi đúng tên việc mình đã làm (script khác bằng tay).
- **Lỗi đã lọt (L12 của qa-reviewer)**: Kết luận "giao diện vẫn đúng" khi chưa so với tài khoản chuẩn: bug mất mô tả của `error_user` bị chấm Low (SD-102 BUG-21); test dương tính chỉ kiểm URL + tên nên không bắt được
- **Quy tắc liên quan**: C-12
- **Nguồn**: P ai-log #13; P qa-reviewer L12

### LC-12. Đổ lỗi nhầm cho reviewer vì script sửa file chạy sai mà không đọc lại

- **Chuyện xảy ra**:
   - AI điền bảng "Xử lý sau review" bằng một script Node.
   - Regex viết trong template literal (dấu `` ` ``) nên dấu gạch chéo ngược trước `|` bị mất, `|` thành phép "hoặc" với chuỗi rỗng: chữ bị chèn vào **dòng tiêu đề** của file, bảng vẫn trống. Script vẫn in "ok". Hai lần qa-reviewer báo "bảng trống", AI kết luận sai là "reviewer ghi đè file" và ghi lý do sai đó vào file review. File review lỗi đã lên nhánh `feat/checkout-sd103` (commit `0195e69`).

- **Phát hiện**: lần thứ 3 điền bảng, AI đọc lại file ngay sau khi chạy script và thấy bảng vẫn trống, dòng tiêu đề dài bất thường.
- **Xử lý**: sửa dòng tiêu đề của 2 file review, điền lại bảng bằng script mới (điền theo từng ô trong đúng mục, dừng nếu không thấy dòng hoặc ô đã có chữ), đính chính nguyên nhân trong 2 file review.
- **Bài học**: script "in ok" chưa chắc đã làm đúng: **đọc lại kết quả** sau mỗi lần sửa file bằng script. Trước khi đổ lỗi cho bên khác, kiểm lại phần việc của mình trước.
- **Quy tắc liên quan**: `doc-standard-core.md` mục 12
- **Nguồn**: P ai-log #15

### LC-13. Chọn tay vài trường hợp khi không gian kết hợp nhỏ

- **Lỗi đã lọt (L13 của qa-reviewer)**: Chọn tay vài trường hợp khi không gian kết hợp nhỏ (SD-103: lỗi định dạng tiền chỉ lộ ở 20/63 kiểu giỏ, bản phân tích đầu bỏ sót với `standard_user`)
- **Quy tắc liên quan**: chưa
- **Nguồn**: P qa-reviewer L13

### LC-14. Điều phối agent: ghi đè nháp, chạm hạn mức, phiếu HITL tự tóm tắt

- **Chuyện xảy ra**: Bài 10 chạy phân tích RB-101 và RB-102 song song. Agent RB-102 ghi đè script nháp của RB-101; Bài 10 chạm hạn mức chi tiêu giữa chừng. Phiếu HITL do orchestrator gộp và rút gọn câu hỏi có nguy cơ sót câu, ý con hoặc đề xuất lệch bản gốc.
- **Xử lý** (`.claude/commands/qa-orchestrator.md`):
   - Mặc định chạy tuần tự từng feature (chốt ở đồ án mẫu 2026-11-27)
   - Chạy song song thì mỗi agent một thư mục nháp, số bug tạm riêng (`BUG-A*`, `BUG-B*`), orchestrator chốt quyết định chung
   - Phiếu HITL do orchestrator tóm tắt phải qua qa-reviewer đối chiếu với `q-and-a.md` (chốt ở đồ án mẫu 2026-11-26)
   - Lượt review 2 chỉ chạy khi lượt 1 còn Nghiêm trọng / Lớn, ngược lại orchestrator tự kiểm và ghi `## Orchestrator tự kiểm` (2026-11-27).

- **Bài học**: song song tiết kiệm thời gian nhưng tốn hạn mức và dễ giẫm chân nhau: chia thư mục, chia số tạm, chốt quyết định chung trước khi chạy. Bản tóm tắt của người điều phối cũng là sản phẩm phải được soát.
- **Bổ sung (2026-11-28 → 29, theo nhật ký phiên làm việc, không có file riêng)**:
   - (1) phiếu HITL #3 do orchestrator viết, qa-reviewer bắt 3 chỗ: chưa nêu đích danh bug cần đăng nhập sai (BUG-37 → BUG-40, 8 lần), ý orchestrator tự thêm chưa ghi là đề xuất, thiếu phương án B của Q13
   - (2) agent sửa review script-gen RB-102 **bị treo** (không tiến triển 600 giây), dừng giữa chừng: orchestrator đối chiếu `git diff` với từng mục review, giao agent mới làm nốt
   - (3) đợt A bug report RB-102 gửi **822 request** vì chạy lại nhiều lần: đợt B đặt trần dưới 400 (thực tế 422), viết xong code mới chạy một lần.
   - Từ đó: chia việc lớn thành đợt, agent tự soát checklist trước khi nộp, `npm run check:docs` trước review.
- **Quy tắc liên quan**: `pipeline-principles-core.md` mục 3 (phiếu HITL), mục 6 (song song)
- **Nguồn**: P ai-log #21

### LC-15. Lần chạy thử đè evidence thật, bộ đếm mới bỏ sót lần chạy cũ

- **Chuyện xảy ra**:
   - Khi review code test RB-101, reviewer chạy thử với server giả (stub) với `EVIDENCE=1` bật, nên ghi thẳng vào `qa-runs/restful-booker-auth-api/evidence/`, đè evidence thật của TC-004 lúc 14h35.
   - Thư mục chưa commit, không có bản sao, nên mất.
   - Cùng đợt, AI thêm bộ đếm "≤ 30 lần đăng nhập sai mỗi ngày UTC" nhưng không ghi bù khoảng 30 lần của lần chạy 14h35: code vẫn cho gửi thêm 30 lần nữa trong ngày, trái tinh thần TD-27 (server dùng chung).

- **Phát hiện**: AI thấy evidence TC-004 chứa dữ liệu giả trước khi commit; qa-reviewer phát hiện file đếm của ngày chưa tồn tại khi được hỏi nên chạy lại lúc nào.
- **Xử lý**: không commit `evidence/` và `run-results/` của RB-101; executor chạy lại toàn bộ ở ngày UTC mới; ghi bù bộ đếm của ngày bằng 30; thêm luật vào `qa-orchestrator.md` và `qa-reviewer.md` (nguyên tắc 12, bài học L19): chỉ executor được ghi vào `qa-runs/`, chạy thử ghi ra thư mục nháp, sao lưu evidence chưa commit trước khi chạy.
- **Bài học**: trước khi chạy một lệnh, biết rõ nó **ghi vào đâu**. Thêm một cơ chế kiểm soát mới thì phải tính cả những gì đã xảy ra trước khi có nó.
- **Lỗi đã lọt (L19 của qa-reviewer)**: Lần chạy thử với server giả (stub) của reviewer dùng lệnh có `EVIDENCE=1`, **đè evidence thật chưa commit** (RB-101 TC-004), không khôi phục được
- **Quy tắc liên quan**: C-08; `pipeline-principles-core.md` mục 6
- **Nguồn**: P ai-log #16; P qa-reviewer L19

### LC-16. Mong đợi hẹp hơn câu trả lời đã duyệt

- **Chuyện xảy ra**: Q7 (f) đã được duyệt: tham số lọc dạng object / mảng / toán tử → "400 (hoặc `[]`), không bao giờ trả toàn bộ, không 5xx". BUG-48 và TC-038 chỉ ghi "400". Nếu dev sửa bằng `200 []` (đúng Q7) thì TC-038 vẫn đỏ: bug "đã sửa" mà test báo chưa.
- **Phát hiện**: qa-reviewer so mong đợi của 20 bug với nguồn: 20/20 có nguồn, riêng BUG-48 hẹp hơn oracle (`reviews/review-defects.md` D1).
- **Xử lý**: người duyệt chốt 2026-11-29 theo đề xuất: TC-038 nhận 400 hoặc `200 []` (không bao giờ toàn bộ, không 5xx), sửa `test-cases.csv` (title, expected, notes), `restful-booker-booking-api.spec.ts` (oracle + bước), `defects.md`.
- **Bài học**: khi tóm tắt câu trả lời Q&A vào expected, sao chép **nguyên văn** điều kiện, kể cả "hoặc". Expected hẹp hơn quyết định gây báo động giả khi bug đã sửa (bài học L20).
- **Lỗi đã lọt (L20 (phần 2) của qa-reviewer)**: mong đợi của TC-038 / BUG-48 **hẹp hơn** câu trả lời Q7 (f) đã duyệt (chỉ 400, trong khi Q&A cho "400 hoặc `[]`"): dev sửa đúng mà test vẫn đỏ
- **Lặp lại**: đồ án bảo mật đầu tiên dựng từ kit (nguồn S ai-log #4, 2026-12-19): mong đợi "không token: 401" hẹp hơn câu trả lời đã duyệt (từ chối là 401 hoặc 403); lộ ở lần chạy thử của bước viết code, trước lần chạy chính thức.
  - Kit chưa có luồng sửa expected ở thời điểm đó, đồ án tự đặt câu hỏi mới và một HITL #1 bổ sung; luồng nay ở `pipeline-principles-core.md` mục 3.1, khối sau bảng bug bị bác.
- **Quy tắc liên quan**: C-10; `pipeline-principles-core.md` mục 3.1
- **Nguồn**: P ai-log #18; P qa-reviewer L20 (phần 2); S bài học 14 (dòng **Lặp lại**)

### LC-17. Ghi tài liệu bằng script làm hỏng ký hiệu đặc biệt

- **Chuyện xảy ra**:
   - Khi xử lý review cuối Bài 10 và làm Bài 11, AI sửa tài liệu bằng script Node để thay chuỗi hàng loạt.
   - Ba lỗi cùng họ: (1) ký hiệu gạch chéo ngược + `n` / `r` trong bài học #19 bị ghi thành ký tự xuống dòng thật, dòng bảng tổng hợp bị cắt đôi
   - (2) regex viết trong chuỗi mất dấu gạch chéo ngược trước `|`, thành biểu thức khớp chuỗi rỗng ở vị trí 0, nên toàn bộ ghi chú bị chèn lên **đầu** file `review-final.md` của RB-102 thay vì vào bảng
   - (3) tên bước workflow `Run Playwright tests (PR: smoke)` có dấu `:` làm YAML không hợp lệ.

- **Phát hiện**: (1) qa-reviewer (review cuối Bài 10, A1) bằng cách đếm dấu backtick lẻ; (2) orchestrator đọc lại file sau khi ghi; (3) orchestrator parse workflow bằng thư viện `yaml` trước khi push. `check:docs` không bắt được (1) vì chỉ quét `qa-runs/<feature>`.
- **Xử lý**: nối lại dòng, gỡ phần chèn và điền bảng bằng công cụ Edit; đổi tên bước; thêm bài học L21 cho qa-reviewer; Bài 11 backlog: mở rộng `check:docs` sang `docs/`, README và kiểm dòng bảng bị cắt.
- **Bài học**: chữ có ký hiệu thoát (gạch chéo ngược, `|`, `:` trong YAML) ghi bằng công cụ sửa chính xác, và **đọc lại sau khi ghi**. Công cụ "im lặng ghi sai" nguy hiểm hơn công cụ báo lỗi.
- **Lỗi đã lọt (L21 của qa-reviewer)**: Ghi tài liệu bằng script (template literal, regex trong chuỗi): `` `\n` ``, `` `\r` `` thành xuống dòng thật làm dòng bảng `ai-log.md` #19 bị cắt; regex mất `\` trước `|` nên chèn chữ lên đầu file review. `check:docs` không bắt được (review cuối Bài 10 A1)
- **Quy tắc liên quan**: `doc-standard-core.md` mục 12 (Bắt buộc từ lần lặp dưới đây)
- **Lặp lại**: đồ án thứ hai (nguồn B ai-log #8, 2026-12-08): thêm quy tắc vào `CLAUDE.md` bằng script Python, chuỗi có `\n` trong heredoc thành xuống dòng thật, cắt đôi một dòng quy tắc; máy kiểm tài liệu không bắt vì dòng không phải dòng bảng; xử lý: đọc lại sau khi ghi, sửa bằng Edit. Theo mục 3.3 ý 2, quy tắc liên quan thành Bắt buộc.
- **Nguồn**: P ai-log #22; P qa-reviewer L21; B ai-log #8

### LC-18. Chọn phiên bản gói khi cài ESLint

- **Chuyện xảy ra**: lệnh `npm install` đầu tiên ghi khoảng phiên bản `^` nên npm lấy bản mới nhất (`eslint` 10.16.0, `typescript-eslint` 8.74.0), trái quy tắc "chỉ dùng bản phát hành ít nhất 2 tuần" (giảm rủi ro gói độc vừa phát hành). Hạ về bản đủ 2 tuần thì `npm audit` báo 7 lỗ hổng mức trung bình (minimatch, tấn công từ chối dịch vụ) đi qua `typescript-eslint` 8.72.2.
- **Xử lý**: `eslint` 10.15.0 và `eslint-plugin-playwright` 2.12.2 giữ quy tắc 2 tuần; riêng `typescript-eslint` dùng 8.74.0 (phát hành 2026-11-23) vì bản này đã vá lỗ hổng, `npm audit` còn 0. Gói chỉ dùng khi phát triển (không chạy trong sản phẩm).
- **Bài học**: quy tắc an toàn chuỗi cung ứng có thể xung đột nhau ("đủ cũ" và "đã vá"). Khi đó so rủi ro cụ thể, chọn một phía và **ghi lý do ngoại lệ**, không im lặng bỏ quy tắc.
- **Quy tắc liên quan**: C-43
- **Nguồn**: P ai-log #23

### LC-19. Priority chép từ severity, severity bị hạ vì "web demo"

- **Chuyện xảy ra**: severity và priority do bug-reporter đề xuất, người duyệt chốt ở HITL #3. Hai nhãn tách về tên nhưng không tách về nội dung:
   - **61/64** report theo đúng cặp High → P1, Medium → P2, Low → P3 (chỉ BUG-06, BUG-09, BUG-12 khác)
   - mỗi `defects.md` có quy tắc priority riêng, viết khác nhau
   - severity bị hạ vì là web demo: BUG-29 (tổng tiền gấp đôi, in cả biên nhận) chỉ High, ghi "Critical nếu là hệ thống thật", trong khi BUG-14 (sai giá) là Critical
   - BUG-35 có đơn trùng có tiền nhưng P2, trái chính quy tắc "sai tiền = P1" của file.
- **Phát hiện**: review QC lead (2026-12-03, phát hiện W4, X1, X2), đếm lại cặp severity / priority của 64 report bằng script.
- **Quyết định của chủ dự án** (B1, 2026-12-03):
   1. BUG-29 High → **Critical** (cùng mức BUG-14); các severity khác giữ như HITL #3.
   2. BUG-35 priority → **P1** (sai tiền = P1).
   3. Một bộ tiêu chí P1 / P2 / P3 chung, ghi ở kế hoạch kiểm thử §5.1 của đồ án mẫu (khung chung nay ở C-16 của `rules-core.md`); chấm lại cả 64 report, chỉ đổi khi tiêu chí nói rõ, mỗi lần đổi ghi một lý do.
- **Kết quả**: 10 report đổi priority (BUG-35, BUG-25, BUG-57 lên P1; BUG-24, BUG-52, BUG-53, BUG-55 lên P2; BUG-46 xuống P2; BUG-18, BUG-40 xuống P3); nay **13/64** khác cặp mặc định. Tổng: 2 Critical · 21 High · 21 Medium · 20 Low; 23 P1 · 23 P2 · 18 P3. Mỗi `defects.md` có mục "Lịch sử thay đổi".
- **Bài học**: severity trả lời "nặng tới đâu" và chấm như hệ thống thật; priority trả lời "sửa gấp tới đâu" theo tiêu chí viết sẵn. Hai cột luôn trùng nhau là dấu hiệu chỉ có một quyết định được chép hai lần.
- **Bổ sung 2026-12-04** (backlog mục 11, chủ dự án uỷ quyền "qa đánh giá và quyết"): QA xét BUG-02 và BUG-40 bằng một tiêu chí Critical chung với BUG-14 / BUG-29 (sai tiền với mọi người dùng ở luồng chính, hoặc vào chức năng cần bảo vệ không cần mật khẩu, công sức gần như bằng 0, không có cách khác).
   - BUG-02 High → **Critical** ở cả 3 report: một dòng cookie với tên tài khoản in sẵn, mọi tài khoản, đặt được hàng. Priority giữ P1.
   - BUG-40 **giữ Medium** / P3: HTTPS chạy đúng, khai thác cần nghe lén mạng và client lỡ dùng `http://`.
   - Tổng mới: 5 Critical · 18 High · 21 Medium · 20 Low (57 bug riêng: 3 / 16 / 20 / 18); priority không đổi (23 P1 · 23 P2 · 18 P3, vẫn 13/64 khác cặp mặc định).
- **Quy tắc liên quan**: C-16, C-14
- **Nguồn**: P ai-log #24

### LC-20. Mã chuẩn ngoài dễ điền từ trí nhớ

- **Việc**: Lấy danh sách OWASP LLM 2026
- **AI đóng góp**: Đọc trang chính thức, lập `docs/owasp-llm-2026.md`
- **Sai sót / rủi ro phát hiện**: Hai đường dẫn trong quy trình không chứa danh sách; dễ điền từ trí nhớ bản 2025
- **Kiểm soát của người**: Chỉ ghi tên nguyên văn từ trang danh sách 2026; điểm chưa xác nhận (LLM08 thay mục nào của 2025) ghi rõ là chưa xác nhận
- **Bài học**: mã của chuẩn đổi theo năm (bản 2025 và 2026 khác nhau ở phần lớn vị trí); số mục phải lấy từ trang chính thức của đúng phiên bản, kèm ngày đọc.
- **Quy tắc liên quan**: `doc-standard-core.md` mục 8 (mã của chuẩn ngoài)
- **Nguồn**: B ai-log #1

### LC-21. Phiên đứt giữa chừng, agent chưa ghi file nên mất toàn bộ công

- **Việc**: Agent `product-owner` làm lại G0 lần 2
- **AI đóng góp**: Sửa 3 file theo 29 việc
- **Sai sót / rủi ro phát hiện**: Phiên làm việc đứt giữa chừng, agent dừng trước khi ghi file, mất toàn bộ công
- **Kiểm soát của người**: Chạy lại, yêu cầu ghi từng file ngay khi sửa xong
- **Bài học**: việc dài chia theo file; ghi xuống đĩa ngay khi xong mỗi file để phiên đứt chỉ mất phần đang làm.
- **Quy tắc liên quan**: chưa
- **Nguồn**: B ai-log #5

### LC-22. Đo độ trễ với đầu vào không đại diện

- **Việc**: Đo độ trễ model
- **AI đóng góp**: Lần thử đầu đo 1 câu ngắn không ngữ cảnh: khoảng 4,2 giây
- **Sai sót / rủi ro phát hiện**: Con số không đại diện: với prompt cỡ thật (khoảng 1.900 token) `qwen2.5:7b` mất 55,8 giây, gấp khoảng 13 lần; nếu dùng số đầu để chốt N thì lịch đo vỡ
- **Kiểm soát của người**: `project-manager` bắt (PM-20261208-2); viết `scripts/probe_latency.py` đo với prompt cỡ thật, có chế độ lượt có tool và nhiều lượt; chuyển `qwen2.5:3b` theo Q-03
- **Bài học**: phép đo dùng để lập lịch hay chốt cỡ mẫu phải chạy trên đầu vào cỡ thật; cùng họ với LC-02, LC-05 (đo sai thứ).
- **Quy tắc liên quan**: C-07
- **Nguồn**: B ai-log #7

### LC-23. Bộ nhớ đệm làm số đo độ trễ lạc quan

- **Việc**: Đo độ trễ để đóng DK-G0-09
- **AI đóng góp**: Đo lượt có tool và nhiều lượt, báo p50 15,0 và 10,5 giây
- **Sai sót / rủi ro phát hiện**: Mọi lần đo gửi cùng một prompt nên Ollama dùng lại bộ nhớ đệm; số đo thật trên CPU là 68,5–76,4 giây, gấp khoảng 4–7 lần
- **Kiểm soát của người**: `qa-reviewer` nghi ngờ (G0DK-02); thêm mã ngẫu nhiên đầu prompt và in thời gian xử lý prompt; bật GPU tích hợp (`OLLAMA_IGPU_ENABLE=1`) đưa `qwen2.5:3b` về p50 12,3–18,2 giây
- **Bài học**: lặp lại cùng đầu vào có thể chỉ đo bộ nhớ đệm; mỗi lần đo phải khác đầu vào hoặc có số chứng minh đệm không tham gia.
- **Quy tắc liên quan**: C-07
- **Nguồn**: B ai-log #9

### LC-24. Tóm tắt mặc định theo trí nhớ ghi sai, lặp ở nhiều lần báo

- **Việc**: Báo tiến độ, liệt kê 7 mặc định DK-G1-04 cho người dùng
- **AI đóng góp**: Tóm tắt các mặc định từ hồ sơ G1
- **Sai sót / rủi ro phát hiện**: Ghi sai mặc định G1-1-15 là "thêm `sku` vào đầu vào `reason-from-customer`", trong khi hồ sơ G1 ghi mặc định là không thêm; lỗi lặp lại ở nhiều lần báo
- **Kiểm soát của người**: `approval-advisor` đọc hồ sơ gốc khi duyệt Q-16 nên quyết đúng; orchestrator kiểm lại bằng `grep G1-1-15 approvals/dot-0/G1-20261208-1.md` và báo đính chính; tóm tắt mặc định phải trích từ hồ sơ, không viết lại theo trí nhớ
- **Bài học**: tóm tắt cho người quyết là nơi sai dễ lan nhất; trích từ hồ sơ gốc, kèm mã mục để người đọc tự kiểm.
- **Quy tắc liên quan**: C-10
- **Nguồn**: B ai-log #10

### LC-25. Phiếu tiếp nhận trỏ về kit trước khi copy

- **Chuyện xảy ra**: bước `[0a]` viết `intake.md` trước khi copy kit sang đồ án; phiếu ghi nguồn là commit của kit và `AGENTS.md` của kit, file không có ở đồ án.
- **Phát hiện**: lượt soát bước tiếp nhận (mức Lớn).
- **Xử lý**: đổi nguồn sang tên file sẽ có ở `docs/qa-kit/` của đồ án sau khi copy.
- **Bài học**: đồ án tự chứa đủ (CK-KICKOFF-10) áp cả cho file viết trước khi copy kit; nguồn là tài liệu của kit thì ghi tên file trong đồ án, không ghi commit hay file chỉ có ở kit.
- **Quy tắc liên quan**: chưa; `template-intake-core.md` ý 10; CK-KICKOFF-10
- **Nguồn**: H ai-log #1; H bài học 10

### LC-26. Dữ liệu test của code mẫu bị máy quét bí mật báo

- **Chuyện xảy ra**: máy quét bí mật (Gitleaks, chế độ `git` và `dir`) báo 2 dòng `generic-api-key` ở test đơn vị của code mẫu: một token demo công khai dùng làm dữ liệu test của hàm che token. Mọi đồ án copy code mẫu đó sẽ gặp cùng cảnh báo.
- **Phát hiện**: lần quét bí mật trước cổng commit lúc đóng đồ án.
- **Xử lý**: xác minh là dữ liệu test, ghi hai dòng vào `.gitleaksignore` của đồ án kèm lý do; ở kit: dữ liệu test dựng lúc chạy, máy kiểm của kit báo chuỗi giống khoá gán cho tên bí mật.
- **Bài học**: dữ liệu test giống bí mật trong code mẫu là cảnh báo giả nhân lên ở mọi đồ án; dựng giá trị lúc chạy thay vì viết chuỗi, và quét code mẫu như quét đồ án.
- **Quy tắc liên quan**: C-39
- **Nguồn**: H ai-log #5; H bài học 14

## 3. Đưa bài học về kit

Vòng này biến sai sót ở một đồ án thành bài học và quy tắc cho đồ án sau.

Sơ đồ cho thấy đường đi của một bài học từ nhật ký AI của đồ án tới phiên bản kit mới. Hình khối: hình bình hành = file, bo tròn = máy kiểm và agent soát, hình thoi = người duyệt hoặc rẽ nhánh; nét đứt là đường quay lại đồ án sau.

```mermaid
flowchart LR
    subgraph DA["Đồ án"]
        AL[/"docs/ai-log.md<br/>Tổng hợp + Chi tiết"/]
        PL{"Đóng đồ án:<br/>chung hay riêng topic?"}
    end
    subgraph KIT["Repo kit"]
        LC[/"lessons-learned-core.md<br/>mã LC-nn"/]
        LT[/"lessons-learned-topic.md<br/>mã LPW-nn"/]
        RU[/"rules-core.md, rules-topic.md<br/>Khuyến nghị hoặc Bắt buộc"/]
        RV(["check-kit, qa-reviewer"])
        US{"Người dùng duyệt<br/>commit, tag"}
        VS[/"CHANGELOG.md<br/>tag kit-vX.Y.Z"/]
    end
    NX[/"Đồ án sau:<br/>docs/qa-kit/"/]
    AL --> PL
    PL -- "chung" --> LC
    PL -- "riêng topic" --> LT
    PL -- "sinh quy tắc" --> RU
    LC --> RV
    LT --> RV
    RU --> RV
    RV --> US
    US --> VS
    VS -.-> NX
    NX -.-> AL

    classDef agent fill:#E1F5EE,stroke:#1D9E75,color:#1b1b1b
    classDef review fill:#E8E6FA,stroke:#6a5fc9,color:#1b1b1b
    classDef human fill:#FAEEDA,stroke:#BA7517,color:#1b1b1b
    classDef file fill:#FAECE7,stroke:#D85A30,color:#1b1b1b
    class RV review
    class PL,US human
    class AL,LC,LT,RU,VS,NX file
```

Đọc sơ đồ:

- Trong đồ án chỉ ghi vào `docs/ai-log.md`; không sửa tài liệu trong kit khi đang làm đồ án.
- Phân loại làm một lần lúc đóng đồ án ([kickoff-checklist-core.md](kickoff-checklist-core.md) mục 7), không phải ở repo kit.
- Mọi thay đổi về kit đi qua máy kiểm của kit và qa-reviewer trước khi người dùng duyệt commit và tag.

### 3.1 Trong đồ án

1. Mỗi sai sót hay quyết định quan trọng của AI ghi vào `docs/ai-log.md` theo khuôn "Tổng hợp" + "Chi tiết" (khuôn ở [kickoff-checklist-core.md](kickoff-checklist-core.md) mục 5), giữ nguyên văn để khi đưa về kit chỉ cần copy.
2. Bài học riêng của đồ án (lỗi reviewer bỏ sót) cũng ghi vào `docs/ai-log.md`, không thêm bảng bài học vào agent qa-reviewer của đồ án.
3. Không sửa `docs/qa-kit/` để ghi bài học mới; quy tắc mới nảy ra khi đang làm thì ghi vào ai-log kèm đề xuất. Khi hai file lệch nhau (`rules-core.md` mục 1), file thua: ở kit: sửa file thua trong cùng commit; ở đồ án: không sửa `docs/qa-kit/`, ghi vào ai-log để mang về kit khi đóng đồ án.

### 3.2 Lúc đóng đồ án

1. Đánh dấu mỗi mục ai-log là "chung" hay "riêng topic" bằng câu hỏi: "bài học này còn đúng khi không dùng công cụ của topic không?".
2. Tách ba loại tri thức (Khuyến nghị; K):
   - quy tắc làm việc → `rules-*`;
   - sự cố đã xảy ra → `lessons-learned-*`;
   - sự thật về một hệ thống cụ thể (giới hạn request, lịch đặt lại dữ liệu) → ở lại đồ án, không vào kit.

### 3.3 Ở repo kit

1. Bài học: cấp mã `LC-` / `L<topic>-` mới (luật số ở [doc-standard-core.md](doc-standard-core.md) mục 9), cột "Ngày" theo ngày xảy ra, dòng **Nguồn** ghi `<tên đồ án> ai-log #n`, giữ nguyên văn.
2. Quy tắc mới: xuất hiện ở 1 đồ án thì vào với hiệu lực Khuyến nghị; lặp lại ở đồ án thứ hai, hoặc từng gây lỗi mức Nghiêm trọng, thì Bắt buộc.
3. Khuyến nghị nào đã được một đồ án dùng thật thì nâng thành Bắt buộc, ghi bằng chứng ở `CHANGELOG.md` của repo kit.
4. Agent cần đổi: qua một lượt soát trước khi dùng.
5. Chạy máy kiểm của kit, qa-reviewer soát phần thay đổi, ghi `CHANGELOG.md`, người dùng duyệt commit, đặt tag.

## Nguồn

- Mục 1, 2: nguồn P: `docs/ai-log.md` (commit `867d71c`) phần "Tổng hợp" và "Chi tiết", nguyên văn; nguồn P: `.claude/agents/qa-reviewer.md` mục 8 (bảng L1–L21), nguyên văn trong dòng "Lỗi đã lọt" và cột "Lần sau soi chỗ nào". Hai link trỏ ra đồ án mẫu (ai-log #23, #24) đổi thành chữ; ký hiệu mức trong LC-14 (ai-log #21) đổi thành "Nghiêm trọng / Lớn" (quyết định chủ kit 8).
- Cột "Lần sau soi chỗ nào" của mục không có dòng L: rút từ dòng "Bài học" hoặc "Xử lý" của cùng mục ai-log, trỏ mã quy tắc.
- Cột "Lần sau soi chỗ nào" của LC-04 bỏ nhãn "L1:", "L7:" cũ, trỏ mã quy tắc (soát QA v0.1 SQ-C08).
- Gộp cặp ai-log và L: #8 với L1, L7; #13 với L12; #16 với L19; #18 với L20 (phần mong đợi); #22 với L21. Bảng đầy đủ ở [sources-core.md](sources-core.md) mục 2.
- Mục 3: quy trình đưa bài học về kit (bản gom `AGENTS.md` mục 5, chỉ ở kit, [sources-core.md](sources-core.md) mục 1; hướng dẫn hợp nhất v0.1, nguồn K); ý tách ba loại tri thức là ý của kit (K).
- Phân loại core / topic giữ như bản gom (#12, #23 ở core); sổ xung đột ở [sources-core.md](sources-core.md) mục 3.
- LC-20 → LC-24, dòng **Lặp lại** của LC-17: nguồn B: `docs/ai-log.md` (commit `bbdc77a`) phần "Tổng hợp", nguyên văn ở khối chi tiết; ngày đổi sang `yyyy-mm-dd`; dòng tổng hợp rút gọn để ô bảng ngắn; phân loại core theo đề xuất QA v0.2 K-10 và G-08; năm mã tạm của hướng dẫn QA v0.2 thành LC-20 → LC-24.
- LC-25, LC-26: nguồn H ([sources-core.md](sources-core.md) mục 1, 2.12), `docs/ai-log.md` và bảng bài học của đồ án hiệu năng đầu tiên, viết gọn; hiệu lực của phần thêm là Khuyến nghị.
