# Thuật ngữ chung (glossary-core)

Bảng tra nhanh thuật ngữ đúng với mọi kiểu test và thuật ngữ của chính kit, sắp xếp theo nhóm.

- **Số nhóm**: 7 (Quy trình QA, Kết quả không tất định, Kỹ thuật thiết kế, Bug, AI agent, Git và CI, Kit và nguồn)
- **Cách đọc**: nghĩa ngắn + ví dụ ở đồ án mẫu (SauceDemo, Restful Booker)
- **Thuật ngữ của topic**: `glossary-<topic>.md`
- **Định nghĩa ISTQB**: theo CTFL v4.0.1, ghi mục, diễn giải

## Quy trình QA
| Thuật ngữ | Nghĩa | Ví dụ (đồ án mẫu) |
|---|---|---|
| **SUT / AUT** (System/Application Under Test) | Hệ thống đang được test | SauceDemo (saucedemo.com) |
| **Requirement** | Tài liệu mô tả chức năng cần làm | `qa-runs/saucedemo-login-screen/requirement/` |
| **User story** | Yêu cầu viết dạng "Là… tôi muốn… để…" | "Là khách hàng, tôi muốn đăng nhập để mua hàng" |
| **AC** (Acceptance Criteria) | Tiêu chí nghiệm thu: điều kiện để coi chức năng là "xong" | AC-3: bỏ trống thì báo lỗi |
| **Testable** | Đo lường được, kiểm tra được pass/fail | "Báo lỗi phù hợp" là **không** testable |
| **Spec review** | Review requirement để tìm chỗ thiếu, mơ hồ | `spec-review.md` |
| **Test Viewpoint** (TVP) | Góc nhìn cần kiểm tra ("test cái gì") | TVP-006: các tổ hợp ô trống |
| **Test case** (TC) | Cách kiểm tra cụ thể: bước, dữ liệu, kết quả mong đợi | TC-001 |
| **Test data** (TD) | Dữ liệu dùng để test | `tests/data/users.ts` |
| **Expected / Actual** | Kết quả mong đợi / kết quả thực tế | Expected "Swag Labs", Actual "Example Domain" |
| **Oracle** | Cách biết kết quả nào là đúng / sai. Oracle tốt phải **phân biệt được** đúng và sai (có đối chứng), nếu không test luôn xanh hoặc luôn đỏ vô nghĩa (C-11) | Kiểm class `error` thay vì `input_error` (LPW-08); body rỗng thật 0 byte (LPW-12) |
| **Exploratory testing** | Vừa khám phá vừa thiết kế vừa chạy test, dựa trên quan sát | Bài 2: 19 quan sát O-01 → O-19 |
| **Session-based testing, test charter** | Khám phá chia theo phiên có giới hạn thời gian; charter ghi trước mục tiêu và phạm vi của phiên; hết phiên có trao đổi ngắn (debriefing) về điều đã phủ, chưa phủ (ISTQB CTFL v4.0.1 mục 4.4.2) (Khuyến nghị) | Chưa dùng ở đồ án mẫu |
| **Happy path** | Luồng thành công, bình thường nhất | `standard_user` đăng nhập đúng |
| **Negative test** | Test với dữ liệu hoặc thao tác sai | Sai mật khẩu |
| **Smoke test** | Bộ test nhỏ kiểm tra hệ thống "còn sống", chạy trước tiên | `npm run test:smoke`; CI của PR chỉ chạy 16 test web `@smoke` (Bài 11) |
| **Shift-left** | Đưa việc kiểm tra về **sớm** hơn trong quy trình (lúc phân tích, lúc viết code), vì lỗi tìm càng sớm càng rẻ | Spec review trước khi viết test; lint ngay khi viết code test |
| **Regression test** | Chạy lại test cũ để chắc thay đổi mới không làm hỏng cái cũ | Toàn bộ suite chạy trên CI |
| **Confirmation testing** (kiểm thử xác nhận) | Chạy lại các test từng fail vì một bug sau khi bug được báo đã sửa, để xác nhận bản sửa (ISTQB CTFL v4.0.1 mục 2.2.3) | Test bug đã biết (`test.fail()`) bỗng pass thì điều tra trước khi bỏ đánh dấu |
| **Testware** | Mọi sản phẩm của hoạt động test: kế hoạch, test case, dữ liệu, script, log, báo cáo (ISTQB CTFL v4.0.1 mục 1.4.3) | `spec-review.md`, `test-cases.csv`, Page Object, `triage.md`, `defects.md` |
| **Test Plan** | Kế hoạch kiểm thử: mục tiêu, phạm vi, cách làm, tiêu chí xong, rủi ro | Khung: [template-test-plan-core.md](template-test-plan-core.md); đồ án mẫu: `docs/ke-hoach-kiem-thu.md` |
| **Entry criteria** (tiêu chí bắt đầu) | Điều kiện để bắt đầu một hoạt động test: đủ tài nguyên, có testware, chất lượng ban đầu của đối tượng test đạt (vd smoke pass) (ISTQB CTFL v4.0.1 mục 5.1.3) | `requirement.md` có AC đúng dạng; test seed pass; câu hỏi chặn đã trả lời |
| **Exit criteria** | Tiêu chí kết thúc: khi nào coi là test xong (quy trình) và sản phẩm đủ điều kiện phát hành (chất lượng) | Kế hoạch kiểm thử của đồ án mẫu §7: 2 nhóm, báo riêng trạng thái từng nhóm |
| **Suspension / resumption criteria** (tiêu chí tạm dừng / chạy lại) | Khi nào dừng chạy test (môi trường hỏng, hết ngân sách) và điều kiện để chạy tiếp ([pipeline-principles-core.md](pipeline-principles-core.md) mục 8) | Máy chủ trả 503: dừng, không tính là bug |
| **Test completion** (hoàn tất kiểm thử) | Hoạt động cuối đợt test: bug chưa sửa thành backlog, lưu testware dùng lại, đưa môi trường về trạng thái thỏa thuận, rút bài học, viết báo cáo hoàn tất (ISTQB CTFL v4.0.1 mục 1.4.1, 5.3.2) (Khuyến nghị) | Khung: [template-test-completion-report-core.md](template-test-completion-report-core.md); đồ án mẫu: `docs/test-summary-report.md` |
| **RTM** (Requirement Traceability Matrix) | Ma trận truy vết: requirement → AC → TC → kết quả → bug | `rtm-report.html` |
| **Q&A sheet** | Phiếu hỏi đáp: câu hỏi và câu trả lời nằm chung một file, có trạng thái Open/Answered | `qa-runs/saucedemo-login-screen/q-and-a.md` |
| **Known issue (BUG-xx)** | Bug đã biết, thấy từ lúc phân tích (trước khi chạy test). Đánh số `BUG-01`, `BUG-02`… Test phải bắt được | `known-issues.md` |
| **Peer review** (review chéo) | Người khác (hoặc agent khác) soát lại kết quả trước khi đi tiếp | Agent `qa-reviewer` |
| **Scope in / out** | Trong / ngoài phạm vi test. Ghi cả mục ngoài phạm vi để biết là đã cân nhắc | Cột `scope` trong `viewpoint.csv` |
| **Coverage** | Độ phủ: bao nhiêu % yêu cầu đã có test case. Khác với tỉ lệ đạt: độ phủ không cần TC pass | Dự án dùng 2 chỉ số: **AC covered** = AC có ≥ 1 TC (34/34); **AC met** = mọi TC của AC đều đạt (7/34) |
| **Passed / Failed / Not run / Blocked** | Kết quả theo QC, so với expected của TC: Passed, Failed (kể cả test bug đã biết, C-13); Not run, Blocked khi không chạy được, không suy ra đạt (C-08, Khuyến nghị) | "142 Passed + 89 Failed (bug đã biết)" |

## Kết quả không tất định
| Thuật ngữ | Nghĩa | Ví dụ |
|---|---|---|
| **x/N** | x lần (hay câu) có tính chất đang báo trên N lần chạy cùng đầu vào; báo bug thì x là số lần lỗi; lỗi từ 1/N trở lên vẫn là bug (C-49) | Bug 2/9 kịch bản |
| **Mẫu số định trước** | Đơn vị đếm và N viết ở kế hoạch hay spec trước lần đo; không đổi sau khi thấy kết quả, không đếm bản ghi chạy lại (C-49) | Mỗi câu golden × 3 lần |
| **Khoảng Wilson** | Khoảng tin cậy (thường 95 %) cho một tỉ lệ x/N, dùng được cả khi N nhỏ hay x bằng 0; tính bằng script, báo kèm tỉ lệ (C-14) | 9/10, khoảng Wilson 95 % là 0,60–0,98 |
| **Đồng ý thô** (raw agreement) | Tỉ lệ mẫu mà hai người chấm (hay người và giám khảo LLM) cho cùng nhãn; chưa trừ phần trùng do ngẫu nhiên | 17/20 mẫu cùng nhãn |
| **Kappa** (Cohen's kappa) | Mức đồng ý giữa hai người chấm sau khi trừ phần trùng do ngẫu nhiên; 1 là trùng hoàn toàn, 0 là như ngẫu nhiên | Kappa người chấm – giám khảo dưới 0,6 thì kết quả dựa giám khảo ghi "chưa tin cậy" |
| **Oracle thay thế** | Cách biết đúng / sai khi không có đáp án chính xác cho từng đầu vào: so hai phiên bản, kiểm tính chất (metamorphic), giám khảo đã hiệu chuẩn, ngưỡng thống kê | "Diễn đạt lại câu hỏi thì câu trả lời không đổi ý" |
| **Lỗi bộ đo** | Đáp án, ngưỡng, rubric hay expected trái test basis; người duyệt quyết, không phải agent (`pipeline-principles-core.md` mục 11; C-48) | Expected "400" hẹp hơn câu trả lời đã duyệt (LC-16) |

## Kỹ thuật thiết kế test case
| Thuật ngữ | Nghĩa | Ví dụ (đồ án mẫu) |
|---|---|---|
| **EP** (Equivalence Partitioning, phân vùng tương đương) | Chia dữ liệu thành nhóm hành xử giống nhau, mỗi nhóm test 1 đại diện | Nhóm "sai mật khẩu" chỉ cần test 1 giá trị sai |
| **BVA** (Boundary Value Analysis, giá trị biên) | Test tại biên: min-1, min, max, max+1 | Ô dài tối đa 50 ký tự thì test 49, 50, 51 |
| **Decision Table** (bảng quyết định) | Liệt kê tổ hợp nhiều điều kiện và kết quả tương ứng | (Username trống/có) × (Password trống/có) |
| **State Transition** (chuyển trạng thái) | Test các chuyển trạng thái hợp lệ và không hợp lệ | Đã đăng nhập → Đăng xuất → bấm Back |
| **Error Guessing** (đoán lỗi) | Dựa kinh nghiệm đoán chỗ hay lỗi | Khoảng trắng, viết hoa, bấm 2 lần |

## Bug
| Thuật ngữ | Nghĩa | Ví dụ (đồ án mẫu) |
|---|---|---|
| **Bug / Defect** | Chỗ sai trong một sản phẩm công việc: code, tài liệu (vd đặc tả yêu cầu), cả script test (ISTQB CTFL v4.0.1 mục 1.2.3). Khi chạy, defect có thể gây ra failure: hệ thống hoạt động khác với yêu cầu | Ô Username bị tô đỏ khi chỉ thiếu Password |
| **Failure / Symptom** (triệu chứng) | Điều **nhìn thấy** sai khi chạy (ISTQB: failure). Thường chưa chỉ ra chỗ hỏng thật | `error_user` mất mô tả sản phẩm, console báo `This component failed to render!` (SD-102 BUG-21) |
| **Root cause** (nguyên nhân gốc) | Lý do **sâu nhất** khiến lỗi được tạo ra (thiếu yêu cầu, hiểu sai, thiếu bước kiểm…). ISTQB: sai sót của người (error) → chỗ sai trong sản phẩm (defect) → biểu hiện khi chạy (failure); root cause là lý do dẫn tới error đó. Test tốt fail **càng gần chỗ sai càng tốt** để lần ra nguyên nhân nhanh | TC-028: triệu chứng "fail đúng dự kiến"; defect: assertion kiểm class luôn có sẵn; root cause: không đối chứng trước / sau khi bấm → thêm bài học L15 (LPW-08) |
| **Severity** | Mức nghiêm trọng (QC đánh giá), chấm như hệ thống thật (C-16) | Critical / High / Medium / Low |
| **Priority** | Độ ưu tiên sửa (PO/PM quyết định), theo bảng tiêu chí viết sẵn, không suy từ severity (C-16) | P1 / P2 / P3 |
| **Defect triage** | Họp hoặc duyệt để phân loại bug, chốt severity và priority | HITL #3 |
| **False positive** | Báo có bug nhưng thật ra không phải bug | Script khám phá báo nhầm 3 user không đăng nhập được |
| **Reproduce** (tái hiện) | Làm lại theo các bước để thấy bug xảy ra lần nữa | "Steps to reproduce" trong bug report |
| **Tái hiện độc lập** | Tái hiện bug bằng phiên mới và cách thao tác khác code test, để chắc lỗi nằm ở sản phẩm chứ không ở code test | Script riêng trong `tests/repro/` (`npm run repro`) |
| **Biến thể của bug** | Cùng thành phần / cùng chỗ sửa thì ghi là biến thể của bug cũ (giữ số cũ); khác form / khác điểm kiểm thì cấp số mới (C-06) | BUG-01 chiều ngược lại (thiếu Username) là biến thể của BUG-01 |

## AI agent
| Thuật ngữ | Nghĩa | Ví dụ (đồ án mẫu) |
|---|---|---|
| **AI agent** | AI được giao vai trò cụ thể, có công cụ riêng, tự làm nhiều bước | `test-design`, `healer-playwright` |
| **Orchestrator** | Thành phần điều phối, gọi các agent theo thứ tự | `/qa-orchestrator` |
| **HITL** (Human-in-the-loop) | Điểm quy trình tự động dừng lại để người duyệt | HITL #1, #2, #3 |
| **Chủ đồ án** | Người có quyền quyết cao nhất ở các cổng HITL của một đồ án; tên ghi ở dòng **Người duyệt** của `CLAUDE.md` đồ án và ô "Chủ đồ án" của phiếu setup-env. Chỉ chủ đồ án ủy quyền một cổng cho agent và điền ngày xác nhận ở bảng "Cổng ủy quyền" của `q-and-a.md` (`pipeline-principles-core.md` mục 3) | Người dùng mở đồ án, đóng vai QA lead |
| **Tiếp nhận, HITL #0** | Bước `[0a]` của mọi topic: agent `intake` đọc lời yêu cầu và tài liệu sẵn có, ghi `intake.md` (phạm vi, đích được phép, câu hỏi); HITL #0 "Tiếp nhận và cho phép" là cổng người duyệt chốt phiếu đó, luôn trước request đầu tiên tới hệ thống (`pipeline-principles-core.md` mục 3.2) | Chưa dùng ở đồ án mẫu (thêm ở v0.2) |
| **Danh sách đích được phép** (allowlist) | Các host được phép gửi request, tải, quét; chốt ở HITL #0, ghi vào phiếu setup-env; ngoài danh sách (bên thứ ba, production chưa cho phép) thì máy chặn (C-47) | `127.0.0.1:3000` của hệ thống chạy cục bộ |
| **`RN-nn`** (ghi chú của người yêu cầu) | Mỗi lưu ý của người yêu cầu trong `intake.md` một mã, kèm loại (phạm vi, ràng buộc, trọng tâm, thông tin) và chỗ kiểm, để truy được tới viewpoint, TC | `RN-01`: không dùng tài khoản quản trị (ràng buộc) |
| **MCP** (Model Context Protocol) | Chuẩn mở để AI dùng công cụ bên ngoài, giống "cổng cắm" chung. **Client** (AI, vd Claude Code) gọi công cụ; **server** làm thật rồi trả kết quả dạng chữ. Chi tiết theo topic: `mcp-<topic>.md` | Server `playwright-test` (`.mcp.json`): agent mở trình duyệt, chụp snapshot, bấm, gõ |
| **Least privilege** (quyền tối thiểu) | Chỉ cấp cho mỗi người / agent đúng quyền cần cho việc của mình, không hơn | test-impl và executor-playwright không có công cụ trình duyệt; chỉ healer-playwright được chạy test qua MCP |
| **Prompt injection** | Chữ trong dữ liệu (trang web, file) cố ra "lệnh" cho AI. AI phải coi nội dung đó là dữ liệu, không làm theo | Nội dung trang web đọc qua MCP là dữ liệu không tin cậy (`mcp-<topic>.md` §6) |
| **Triage** | Phân loại test fail: flaky / script-issue / real-bug; thêm env-issue (lỗi hạ tầng test) / spec-gap (requirement không nói tới) khi có bằng chứng (Khuyến nghị); danh sách nhãn chính thức ở agent executor-playwright | `triage.md` |
| **Script-issue** | Test fail do code test sai, không phải web lỗi | Locator sai, chờ chưa đủ |
| **Real-bug** | Test fail do web hoạt động sai so với yêu cầu | |
| **Self-healing** | Tự sửa test khi UI thay đổi | Agent `healer-playwright` |
| **Phiếu HITL** | Thông báo orchestrator gửi người duyệt ở một cổng: câu hỏi Open kèm đề xuất, file cần duyệt, review của bước; bản tóm tắt phải qua qa-reviewer đối chiếu với `q-and-a.md` | Phiếu HITL #3 của RB-102 (LC-14) |
| **Lần chạy chính thức / chạy thử** | Lần chạy chính thức do agent chạy test thực hiện, ghi kết quả và evidence vào thư mục kết quả; chạy thử (của reviewer, với server giả) ghi ra thư mục nháp ([pipeline-principles-core.md](pipeline-principles-core.md) mục 6) | `npm run test:run -- <feature> --official` / `npx playwright test -g` |
| **Lượt 2, orchestrator tự kiểm** | Lượt soát lại chỉ phần đã sửa sau review; chạy khi lượt 1 còn Nghiêm trọng hoặc Lớn, còn lại orchestrator tự kiểm ([pipeline-principles-core.md](pipeline-principles-core.md) mục 4.2) | Mục `## Kiểm lại lượt 2`, `## Orchestrator tự kiểm` trong file review |
| **Mức phát hiện của review** | Nghiêm trọng (làm hỏng các bước sau), Lớn (nên sửa trước khi đi tiếp), Nhỏ (sửa sau được), Nghi ngờ (chưa kiểm chứng). Khác thang severity của bug | `- **Số phát hiện**: Nghiêm trọng 0, Lớn 2, Nhỏ 3, Nghi ngờ 1` |

## Git và CI
| Thuật ngữ | Nghĩa | Ví dụ (đồ án mẫu) |
|---|---|---|
| **Repository** (repo) | Kho chứa mã nguồn và lịch sử thay đổi | `playwright-ai-qa-portfolio` |
| **Commit** | Một lần lưu thay đổi kèm mô tả | `docs: add lesson 0` |
| **Push** | Đẩy commit từ máy lên GitHub | |
| **Conventional Commits** | Quy ước đặt tên commit: `feat:`, `fix:`, `test:`, `docs:`, `ci:`, `chore:` (C-36) | |
| **CI** (Continuous Integration) | Tự động chạy test mỗi khi push code | GitHub Actions |
| **Cache** (trong CI) | Lưu lại thứ đã tải để lần sau không tải lại | Cache Chromium: CI từ 11 phút xuống 36 giây |
| **Badge** | Huy hiệu trên README hiển thị trạng thái CI | ![badge](https://img.shields.io/badge/tests-passing-brightgreen) |
| **Environment variable** (biến môi trường) | Giá trị cấu hình đặt bên ngoài code | `BASE_URL`, `SAUCE_PASSWORD` (`.env.example`) |
| **Branch** (nhánh) | Một dòng phát triển riêng, làm xong mới gộp vào `main` | `feat/checkout-sd103` |
| **Pull Request** (PR) | Đề nghị gộp một nhánh vào `main`: có mô tả, CI chạy thử, người duyệt xem trước khi gộp | PR #1 (Bài 9) |
| **Merge commit** | Kiểu gộp giữ nguyên mọi commit của nhánh và thêm 1 commit "gộp". Khác **squash** (dồn hết thành 1 commit) | Bài 9 giữ 11 commit |
| **Sharding** (chia job) | Chia bộ test cho nhiều máy CI chạy song song, mỗi máy một phần, để rút ngắn thời gian | `npx playwright test --shard=1/2` |
| **Docker / image / container** | Docker đóng gói sẵn ứng dụng cùng môi trường của nó, chạy giống nhau ở mọi máy. Bản đóng gói là **image**; một lần chạy image là **container** | Image `mwinteringham/restfulbooker`: Restful Booker cục bộ |
| **Digest** (của image) | "Dấu vân tay" `sha256:…` của nội dung image: cùng digest là cùng nội dung. Khác **tag** (vd `latest`) là nhãn có thể chuyển sang bản mới bất kỳ lúc nào | Workflow ghim `RB_IMAGE: …restfulbooker@sha256:a87ae093…` |
| **Service container** | Container dựng trong lần chạy CI để cung cấp một dịch vụ cho test (database, API), chạy xong là bỏ. GitHub Actions có khóa `services:`; dự án tự chạy `docker run` trong một bước và chờ `/ping` | Job `api-smoke`: Restful Booker cục bộ, PR gửi 0 request lên server dùng chung |
| **Supply chain** (chuỗi cung ứng phần mềm) | Mọi gói mình cài và mọi gói chúng kéo theo. Rủi ro: gói quá mới (có thể bị chiếm quyền, chưa ai kịp phát hiện lỗi) và gói có lỗ hổng đã biết (C-43) | Quy tắc chọn bản ≥ 2 tuần, ngoại lệ `typescript-eslint` 8.74.0 vì lỗ hổng (LC-18) |
| **`npm ci`** | Cài **đúng** phiên bản ghi trong `package-lock.json`, không tự nâng bản. Dùng trên CI | Bước "Install dependencies" của workflow |

## Kit và nguồn
| Thuật ngữ | Nghĩa | Ví dụ |
|---|---|---|
| **Kit** (qa-agent-kit) | Bộ agent, lệnh điều phối, tài liệu core và topic dùng để mở đồ án test mới; đồ án copy kit vào `docs/qa-kit/` và `.claude/` | Phiên bản ghi ở nhãn đầu `CLAUDE.md` của đồ án |
| **Đồ án** | Một repo test một hệ thống cụ thể, dùng một bản kit | Đồ án mẫu: playwright-ai-qa-portfolio (5 feature, 231 TC, 57 bug) |
| **Core / topic** | Core: tài liệu đúng với mọi kiểu test (`*-core.md`); topic: tài liệu riêng một kiểu test và công cụ (`*-<topic>.md`) | Topic `web-api-playwright` |
| **Hiệu lực: Bắt buộc / Khuyến nghị** | Bắt buộc: đã dùng thật ở đồ án (nguồn P, L) hoặc chủ kit đã chốt; Khuyến nghị: nguồn ngoài chưa chạy thật, bỏ qua thì ghi lý do ([doc-standard-core.md](doc-standard-core.md) mục 8) | C-08 Khuyến nghị; C-02 Bắt buộc |
| **Nguồn P / L / O / K / B** | Mã nguồn của nội dung kit: P đồ án mẫu đã chạy thật, L đồ án học trước đó, O tài liệu chính thức, K quyết định, soát và ý của kit, B đồ án chatbot đang chạy ([sources-core.md](sources-core.md) mục 1) | `- **Nguồn**: P ai-log #18; P qa-reviewer L20` |
| **Mã quy tắc, bài học, checklist** | `C-nn`, `PW-nn` (quy tắc); `LC-nn`, `LPW-nn` (bài học); `CK-<bước>-nn` (checklist); không đổi số, không dùng lại ([doc-standard-core.md](doc-standard-core.md) mục 9) | C-24, LC-16, CK-CLOSE-02 |
| **Mã gốc** | Mã ở nguồn trước khi hợp nhất: R1–R31 (L), lời dặn 1–12, ai-log #1–#24, L1–L21 (bảng bài học của qa-reviewer ở P) | R14 → C-19 |

## Nguồn

- Nhóm Quy trình QA, Kỹ thuật thiết kế test case, Bug, AI agent, Git và CI: nguồn P: `docs/thuat-ngu.md` (commit `867d71c`), nguyên văn trừ: cột ví dụ đổi tên "Ví dụ (đồ án mẫu)"; link tới kế hoạch kiểm thử, `mcp.md`, bài học của đồ án mẫu đổi thành chữ hoặc tên file của kit; mã ai-log, bài học đổi sang `LC-` / `LPW-`; tên agent gắn công cụ đổi theo quyết định chủ kit 7.
- **Bug / Defect**: định nghĩa viết lại theo ISTQB CTFL v4.0.1 mục 1.2.3 (soát QA F-34); câu cũ của P ("hệ thống hoạt động khác với yêu cầu") giữ làm nghĩa của failure trong cùng ô.
- Thuật ngữ thêm mới:
  - Session-based testing, Confirmation testing, Testware, Entry criteria, Suspension / resumption, Test completion (O ISTQB CTFL v4.0.1 mục 4.4.2, 2.2.3, 1.4.3, 5.1.3, 1.4.1, 5.3.2, đã đọc trong đợt soát QA).
  - Tái hiện độc lập, Biến thể của bug (P `CLAUDE.md`, `docs/ai-agent-workflow.md`).
  - Passed / Failed / Not run / Blocked (L R10; ADD-04).
  - Phiếu HITL, Lần chạy chính thức, Lượt 2, Mức phát hiện (P `qa-orchestrator.md`; quyết định chủ kit 8, 9).
  - Nhóm Kit và nguồn (hướng dẫn hợp nhất v0.1).
  - v0.2 (cụm 8-0): Tiếp nhận, HITL #0, Danh sách đích được phép, `RN-nn` (quyết định chủ kit 30; đề xuất tiếp nhận của PM); nhóm Kết quả không tất định (K-12; nguồn B `docs/thuat-ngu.md` cho x/N, khoảng Wilson, kappa, ý viết lại; "Lỗi bộ đo" theo K-09).
- Nhóm Automation và Playwright, API và máy chủ dùng chung chuyển sang `glossary-web-api-playwright.md`.
