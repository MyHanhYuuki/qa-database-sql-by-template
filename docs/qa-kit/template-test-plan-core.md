# Khung kế hoạch kiểm thử (template-test-plan-core)

Khung trống của kế hoạch kiểm thử: test cái gì, bằng cách nào, tiêu chí bắt đầu / dừng / tạm dừng, ai quyết.

- **Khung**: ISO/IEC/IEEE 29119-3 (Test Plan), rút gọn theo kế hoạch đã dùng ở đồ án mẫu
- **Dùng khi**: mở đồ án, trước feature đầu tiên (CK-KICKOFF-14)
- **Ví dụ đã điền**: `example-test-plan-<topic>.md`
- **Nguồn**: nguồn P: `docs/ke-hoach-kiem-thu.md`; O ISTQB 5.1.3; ý của kit (K)

## Cách dùng

1. Copy khối "Khung" vào file kế hoạch của đồ án (đồ án mẫu: `docs/ke-hoach-kiem-thu.md`); cập nhật khi thêm hệ thống hay đổi tiêu chí; bỏ dấu `<…>` khi điền.
2. Điền theo bảng "Hướng dẫn điền theo mục"; mục không áp dụng thì ghi "Không áp dụng" kèm lý do, không xoá mục.
3. Mở đầu file theo [doc-standard-core.md](doc-standard-core.md) mục 1, 5 (dòng `ke-hoach-kiem-thu.md`).
4. Ghi "Thời điểm viết" ở `## Ghi chú`: viết trước khi test hay tổng hợp lại sau khi test (hồi cứu).
5. qa-reviewer soát kế hoạch theo họ CK-PLAN (agent qa-reviewer), ghi `reviews/review-test-plan.md` ở gốc repo đồ án; người duyệt chốt trạng thái (CK-KICKOFF-17). (Khuyến nghị; soát v0.1 lượt 2 của qa-reviewer, R2-13)
6. Viết theo giọng văn ở [doc-standard-core.md](doc-standard-core.md) mục 15: kế hoạch nêu trạng thái hiện tại; mỗi lần sửa ghi một dòng ở mục "Lịch sử thay đổi" (ngày, thay đổi, lý do). (Khuyến nghị; W bài học 15)

## Khung

````markdown
# Kế hoạch kiểm thử và họp khởi động (Test kickoff)

Kế hoạch kiểm thử: test cái gì, bằng cách nào, tiêu chí bắt đầu / dừng, ai quyết.

- **Phiên bản**: <1.0> · <yyyy-mm-dd>
- **Người duyệt**: <tên (vai)> · **Trạng thái**: <bản nháp / đã duyệt ngày …>
- **Phạm vi**: <hệ thống, tính năng>
- **Khung**: ISO/IEC/IEEE 29119-3 (mẫu Test Plan), rút gọn
- **Liên quan**: <bảng thuật ngữ> · <tổng quan dự án>

## 1. Bối cảnh và mục tiêu kiểm thử
**Bối cảnh.** <hệ thống là gì; có đội phát triển, PO thật không; ai viết requirement, ai trả lời câu hỏi; pipeline AI agent và các điểm HITL>

**Mục tiêu kiểm thử.**
1. <kiểm chứng từng AC bằng test case truy vết được hai chiều>
2. <tìm bug, báo bug kèm bằng chứng và tái hiện độc lập>
3. <tự động hóa mọi test case tự động được; chạy lặp lại được trên CI>
4. <không gây hại cho hệ thống dùng chung (nếu có)>
5. <mọi kết quả do AI tạo ra đều được kiểm chứng trước khi dùng>

## 2. Hệ thống được test và tính năng
| Hệ thống | Tính năng | Mã feature (ticket) | Màn hình / endpoint | Trạng thái |
|---|---|---|---|---|
| <hệ thống> | <tính năng> | `<feature>` (<ticket>) | <…> | <dự kiến / đã test> |

### 2.1 <Hệ thống>
- **Bản công khai để tham khảo**: <link công khai của cùng phiên bản; không có thì repo nguồn; không có cả hai: "Không có">
- **Môi trường chạy test**: <nơi test chạy; lý do khi khác bản công khai>
- <tài khoản test, vai; điểm rủi ro đặc thù (phiên, dữ liệu dùng chung, đặt lại dữ liệu)>

## 3. Phân tích rủi ro và chiến lược theo tính năng
- Rủi ro = **khả năng xảy ra (K, 1 – 3) × mức ảnh hưởng (A, 1 – 3)**, chấm riêng cho từng tính năng, có ghi lý do.
- Mức rủi ro **không** suy từ tỉ lệ TC `priority = high` hay từ số bug đã tìm được.

**Thang chấm**
- **Khả năng (K)**: <độ phức tạp của luồng và số trạng thái; số biến thể dữ liệu / tài khoản / định dạng; điểm yếu đã biết của loại hệ thống>
- **Ảnh hưởng (A)**: 3 = <tiền, xác thực / kiểm soát truy cập, ghi sai hoặc mất dữ liệu>; 2 = <hiển thị sai làm người dùng quyết định sai, còn cách tránh>; 1 = <giao diện, câu chữ>
- **Mức**: K × A = 1 – 2 **Thấp**, 3 – 4 **Trung bình**, 6 – 9 **Cao**.

**Chấm rủi ro**
| Tính năng | K | A | Mức | Lý do |
|---|---|---|---|---|
| <tính năng> | <1–3> | <1–3> | <K×A, mức> | <K: …; A: …> |

**Mức rủi ro quyết định gì**
- **Độ sâu test**: <mức cao: phủ đủ tổ hợp khi không gian nhỏ, đủ chuyển trạng thái, đọc lại dữ liệu sau mọi lần ghi; mức trung bình: …>
- **Priority của TC suy từ rủi ro**: <TC kiểm phần có A = 3 của tính năng mức Cao là `high`; A = 2 là `medium`; còn lại `low`>

**Chiến lược theo tính năng**
| Tính năng | Rủi ro chính | Mức | Loại test | Kỹ thuật thiết kế | Dữ liệu | Môi trường | Tự động / tay |
|---|---|---|---|---|---|---|---|
| <tính năng> | <…> | <…> | <…> | <EP, BVA, bảng quyết định, chuyển trạng thái, đoán lỗi> | <…> | <…> | <…> |

## 4. Phạm vi trong và ngoài
- **Trong phạm vi**: <…>
- **Ngoài phạm vi**: <…> (chỉ ghi nhận quan sát, không đánh pass / fail)
- **Trình duyệt / nền tảng**: <…>
- **Tải trên hệ thống dùng chung**: <không test tải; số request ước lượng trước và giới hạn (mục 6)>
- **Theo từng feature**: điểm trong / ngoài phạm vi chi tiết ở tài liệu phân tích yêu cầu và viewpoint của feature.

## 5. Cách tiếp cận
- **Quy trình**: <các bước của pipeline topic, qa-reviewer soát sau mỗi bước, các cổng HITL (#0 → #3 và cổng riêng của topic); tham chiếu `pipeline-<topic>.md`, không vẽ lại>
- **Mức test (test level)**: <…>
- **Loại test**: <…>
- **Kỹ thuật thiết kế**: <…>; trước khi viết test case, khám phá hệ thống thật và ghi quan sát `O-xx`.
- **Oracle (căn cứ để biết đúng / sai)**: lấy từ requirement hoặc câu trả lời đã duyệt trong `q-and-a.md`, **không** lấy từ hành vi hiện tại của hệ thống.
- **Bug đã biết**: <cách giữ test đỏ có chủ đích, không dùng skip để che bug>
- **Tái hiện độc lập**: <script riêng / bằng tay, số lần>
- **Tự động hóa**: <mẫu thiết kế code, quy tắc locator, máy kiểm trước khi chạy>
- **Chiến lược hồi quy theo CI**: <PR chạy gì, nhánh chính chạy gì, lịch chạy đầy đủ>
- **Lịch chạy**: <thứ tự nhóm test (tag), nhóm tốn tài nguyên chạy khi nào, ngân sách request>

### 5.1 Quản lý bug: severity và priority
Severity và priority chấm riêng, trả lời 2 câu hỏi khác nhau (C-16 trong `docs/qa-kit/rules-core.md`).
- **Severity** (mức nghiêm trọng, QA chốt ở HITL #3): chép bảng severity của C-16 (bảng tiêu chí duy nhất của kit), thay cột ví dụ bằng ví dụ của đồ án: <Critical / High / Medium / Low của đồ án>
- **Priority** (mức ưu tiên sửa, QA đề xuất, PO chốt): chọn theo bảng dưới (thang P1–P3 của C-16), không suy từ severity; bug có thể không sửa thì đề xuất `Deferred`.

| Priority | Khi nào | Ví dụ |
|---|---|---|
| **P1**: sửa trước release | <…> | |
| **P2**: nên sửa trong đợt này | <…> | |
| **P3**: sửa khi tiện | <…> | |

Yếu tố điều chỉnh: <…>

Cách dùng:
- Chỉ đổi priority khi bảng trên nói rõ; mỗi lần đổi ghi một lý do ngắn ở bug report và ở mục "Lịch sử thay đổi" của `defects.md`.
- Biến thể bug cũ giữ priority của ticket gốc, trừ khi ghi rõ khác.

### 5.2 Cỡ mẫu và số lần lặp
- **Kết quả không tất định**: <có / không; nếu có: đơn vị đếm, N mỗi nhóm, cách tính khoảng tin cậy (C-49)>
- **Số lần lặp của phép đo**: <số lần chạy mỗi kết luận, cách báo độ dao động (C-07)>
- **Nhãn chập chờn**: <topic cho dùng hay không; không dùng thì lỗi 1/N là bug>

## 6. Môi trường và dữ liệu test
| Môi trường | Địa chỉ / cách chạy | Dùng cho | Lưu ý |
|---|---|---|---|
| <…> | <biến môi trường> | <…> | <dùng chung? đặt lại dữ liệu? có thể ngủ / 503?> |

**Dữ liệu test**
- <tài khoản, mật khẩu đọc từ biến môi trường nào>
- <dữ liệu riêng mỗi lần chạy, kiểm chủ sở hữu, dọn dẹp>
- **Ngân sách**: <request / lần đăng nhập sai mỗi kỳ; nhóm tốn tài nguyên mặc định bị bỏ>
- Không dùng mật khẩu thật; không commit `.env`, token, đường dẫn máy.

### 6.1 Giới hạn tác động lên hệ thống được test
- **Đích được phép**: <danh sách host đã chốt ở HITL #0, `intake.md` mục 6; production, bên thứ ba: không, trừ khi ghi rõ ai cho phép (C-47)>
- **Giới hạn**: <RoE (security), cho phép tải và pre-flight (performance), số request, giờ được chạy, tiêu chí dừng khẩn>
- **Ngân sách**: <request, tải, token giám khảo, giờ thiết bị mỗi kỳ>
- **Công cụ tự gửi dữ liệu ra ngoài**: <đã tắt / người duyệt cho phép (C-42)>

## 7. Tiêu chí bắt đầu, kết thúc, tạm dừng
**Tiêu chí bắt đầu (entry)**
- <requirement có AC đúng dạng máy đọc được>
- <môi trường sống: test seed / kiểm sức khỏe pass>
- <câu hỏi chặn đã trả lời ở HITL #1; test case đã duyệt ở HITL #2 trước khi viết code>

**Tiêu chí kết thúc (exit)**: 2 nhóm, báo trạng thái riêng từng nhóm trong báo cáo hoàn tất.

**Nhóm 1: tiêu chí hoàn tất kiểm thử (quy trình)**
- 100 % AC có ít nhất 1 test case. Mỗi test case truy vết được về AC.
- Mọi test case `automatable` đã có code, và hoặc **pass**, hoặc **fail kèm bug report đã duyệt**.
- Mọi test case `manual-only` / `semi-auto` có kết quả: Passed, Failed kèm bug đã duyệt, hoặc Blocked có quyết định của người duyệt. (Khuyến nghị; O ISTQB CTFL v4.0.1 mục 5.1.3; soát QA v0.1 SQ-B01)
- Mọi bug chưa đóng có test bắt; bug đã đóng có test pass sau khi gỡ đánh dấu.
- Không còn test chập chờn chưa rõ nguyên nhân.
- CI xanh: <ngưỡng thời gian của PR và của bộ đầy đủ>; 0 test flaky (pass nhờ retry) trong báo cáo CI gần nhất.
- Phát hiện của qa-reviewer ở review cuối đã xử lý; RTM sinh lại từ kết quả chạy chính thức.
- Mọi dòng của bảng "Cổng ủy quyền" ở `q-and-a.md` của từng feature có ngày xác nhận của chủ đồ án.
- Trạng thái nhóm 1: <đạt / không đạt>.

**Nhóm 2: tiêu chí sẵn sàng phát hành (chất lượng sản phẩm)**
- Không còn bug **Critical / High** đang mở (mọi trạng thái trừ `Closed`, `Rejected`, `Duplicate`; `Fixed` / `Retest` vẫn mở), trừ bug có quyết định chấp nhận rủi ro ghi rõ (ai chốt, ngày, lý do).
- Mọi bug P1 đã biết có test bắt được, kể cả các biến thể đã tái hiện.
- Báo cáo hoàn tất ghi rõ khuyến nghị phát hành (phát hành / không phát hành, điều kiện kèm theo).
- Trạng thái nhóm 2: <đạt / không đạt>.

**Tiêu chí tạm dừng (suspension)**
- <môi trường không sống: lỗi môi trường, dừng chạy, không tính là bug>
- <hết ngân sách trong kỳ: dừng nhóm đó tới kỳ sau; chỉ mở lại khi người dùng đồng ý>
- <dữ liệu bị đặt lại giữa lần chạy>
- <giao diện đổi lớn: dừng, quay lại bước khám phá>
- <chạm hạn mức token AI: dừng ở điểm có file trung gian>

**Tiêu chí chạy lại (resumption)**: điều kiện gây tạm dừng đã hết và người dùng xác nhận chạy tiếp.

## 8. Lịch và sản phẩm bàn giao
| Đợt / mốc | Hoạt động | Sản phẩm bàn giao |
|---|---|---|
| <…> | <phân tích, thiết kế, viết code, chạy, bug report, RTM, hoàn tất> | <file> |

## 9. Vai trò và trách nhiệm (RACI rút gọn)
<bảng vai và bảng RACI theo `pipeline-principles-core.md` mục 1.1, điền tên người duyệt, PO / dev thật hay giả định>

## 10. Giao tiếp và điểm duyệt (HITL)
| Điểm duyệt | Sau bước | Người duyệt nhận | Người quyết | Đầu ra |
|---|---|---|---|---|
| HITL #0 | <tiếp nhận `[0a]`> | <`intake.md`, câu hỏi mục "Tiếp nhận"> | <…> | <phạm vi, đích được phép> |
| HITL #1 | <…> | <…> | <…> | <…> |
| HITL #2 | <…> | <…> | <…> | <…> |
| HITL #3 | <…> | <…> | <…> | <…> |

Quy tắc giao tiếp:
- Agent chỉ trao đổi qua file; chỉ orchestrator gọi agent.
- Phiếu HITL do orchestrator tóm tắt phải qua qa-reviewer đối chiếu với `q-and-a.md`.
- Báo tiến độ 4 phần: Đã xong (kèm kết quả kiểm chứng), Đang làm, Sắp làm, Cần người dùng quyết.
- Quyết định của feature ghi vào `q-and-a.md`; quyết định cấp dự án và sai sót của AI ghi vào `docs/ai-log.md`.
- Mọi commit / push phải được người dùng xác nhận trước.
- <Cổng dự kiến ủy quyền cho agent (khi có): cổng, phạm vi; mỗi lần ủy quyền ghi ở bảng "Cổng ủy quyền" của `q-and-a.md`>

## 11. Rủi ro dự án và cách xử lý
| Rủi ro | Cách xử lý |
|---|---|
| <…> | <…> |

## 12. Câu hỏi mở và giả định
**Giả định**
- <…>

**Câu hỏi mở**
| # | Câu hỏi | Ai trả lời | Hạn |
|---|---|---|---|
| 1 | <…> | <…> | <…> |

## Ghi chú
- Tài liệu này là **kế hoạch kiểm thử**; hồ sơ dự án (mục đích, công cụ, tiến độ, số liệu) nằm ở <tổng quan dự án>.
- **Thời điểm viết**: <trước khi test / tổng hợp lại sau khi test>.

## Phụ lục: biên bản họp khởi động
<thông tin buổi họp, chương trình, bảng quyết định, bảng việc cần làm theo `kickoff-checklist-core.md` mục 6>

## Lịch sử thay đổi
| Ngày | Phiên bản | Thay đổi | Lý do |
|---|---|---|---|
| <yyyy-mm-dd> | <1.0> | <bản đầu> | <…> |
````

## Hướng dẫn điền theo mục

| Mục | Điền gì | Ví dụ (đồ án mẫu) | Quy tắc liên quan |
|---|---|---|---|
| 1 | Bối cảnh: có PO / dev thật không; ai viết requirement, ai trả lời câu hỏi | Web demo và API demo công khai, có bug cố ý; requirement do QA lead viết thành ticket SD-1xx, RB-1xx | C-17, C-18 |
| 2 | Mỗi tính năng một dòng, mã feature theo `pipeline-<topic>.md`; mục 2.1 ghi bản công khai để tham khảo và môi trường chạy test thành hai dòng (`doc-standard-core.md` mục 15) | `saucedemo-login-screen` (SD-101), `restful-booker-booking-api` (RB-102) | C-20 |
| 3 | Chấm K × A trước khi thiết kế test; ghi lý do từng ô | Thanh toán: K 3 × A 3 = 9 Cao (tiền, đơn hàng, 63 tổ hợp giỏ); đồ án mẫu chấm hồi cứu, đã ghi là thiếu sót | C-46 |
| 4 | Ghi cả phần ngoài phạm vi để biết đã cân nhắc | Hiệu năng, bảo mật chuyên sâu, mobile thật: chỉ ghi quan sát | |
| 5 | Oracle, bug đã biết, tái hiện độc lập, CI, lịch chạy | PR chạy kiểm kiểu + lint + `@smoke`; nhánh chính chạy đủ bộ web; API đầy đủ hằng tuần | C-09, C-13 |
| 5.1 | Bảng tiêu chí severity / priority của đồ án | Critical = sai tiền với mọi người dùng ở luồng chính, hoặc vào chức năng cần bảo vệ không cần mật khẩu; bảng P1 / P2 / P3 ở C-16 | C-16 |
| 5.2 | Kết quả không tất định thì ghi N và đơn vị trước lần đo; topic không có thì ghi "Không áp dụng" | Không áp dụng (web, test tất định; nhãn `flaky` theo PW-21) | C-49, C-07 |
| 6 | Môi trường dùng chung hay riêng, ngân sách, cách dọn | 30 lần đăng nhập sai mỗi ngày UTC; khoảng 1000 request cho lần chạy thỉnh thoảng | C-39, C-45 |
| 6.1 | Đích, giới hạn tác động, ngân sách; lấy từ `intake.md` đã chốt ở HITL #0 | Chỉ host của hệ thống test công khai, 30 lần đăng nhập sai mỗi ngày UTC | C-47, C-42 |
| 7 | Tiêu chí bắt đầu theo ISTQB: đủ tài nguyên, có testware, chất lượng ban đầu đạt (vd smoke pass); tiêu chí kết thúc 2 nhóm; tạm dừng, chạy lại | Nhóm 1 đạt, nhóm 2 không đạt (3 Critical + 16 High còn Open) | C-08, `pipeline-principles-core.md` mục 8 |
| 8 | Mốc theo đợt, sản phẩm bàn giao từng mốc | Theo bài học 1 → 11 | |
| 9 | Vai và RACI; PO / dev giả định thì ghi rõ | Severity do QA chốt; priority ghi "đề xuất, PO chốt" | `pipeline-principles-core.md` mục 1.1 |
| 10 | Bảng HITL của topic (người nhận file gì, người quyết, đầu ra); cổng ủy quyền cho agent ghi ở bảng "Cổng ủy quyền" của `q-and-a.md` (`pipeline-principles-core.md` mục 3) | HITL #3 nhận `triage.md` + review executor, đầu ra là danh sách bug được duyệt kèm severity | C-27, C-35 |
| 11 | Rủi ro dự án (không phải rủi ro sản phẩm) | Hạn mức token AI chạm giữa chừng; agent chạy song song ghi đè nháp; phụ thuộc gói | C-43, LC-14 |
| 12 | Giả định và câu hỏi mở có người trả lời và hạn | Bản cục bộ của hệ thống có cùng hành vi với bản công khai không | |

- Ví dụ đầy đủ đã điền: `example-test-plan-<topic>.md`.
- Khi nào nên có tiêu chí thoát theo thời gian hay ngân sách: hết thời gian hay ngân sách cũng là tiêu chí kết thúc hợp lệ nếu người liên quan chấp nhận rủi ro (Khuyến nghị; O ISTQB CTFL v4.0.1 mục 5.1.3).
- Ghi lý do cho mọi mục ngoài phạm vi và mọi giả định; liệt kê rủi ro kèm biện pháp, không chỉ liệt kê rủi ro (Khuyến nghị; K).

## Nguồn

- Khung: nguồn P: `docs/ke-hoach-kiem-thu.md` (commit `867d71c`), giữ nguyên tên và thứ tự mục 1–12, "Ghi chú", "Phụ lục"; câu chung giữ nguyên văn (thang chấm rủi ro, oracle, tiêu chí kết thúc 2 nhóm, tạm dừng, quy tắc giao tiếp, cách dùng bảng priority); giá trị của đồ án mẫu đổi thành ô `<…>` và đưa vào cột "Ví dụ (đồ án mẫu)".
- Mục 5 dòng "Lịch chạy": soát QA v0.1 (bản đồ phủ ISTQB, hoạt động hiện thực).
- Mục 7 tiêu chí bắt đầu theo ISTQB, tiêu chí thoát theo thời gian / ngân sách: O ISTQB CTFL v4.0.1 mục 5.1.3, đã đọc trong đợt soát QA.
- Ý ghi lý do cho ngoài phạm vi và biện pháp cho rủi ro: ý của kit (K), Khuyến nghị.
- Sửa sau soát v0.1 lượt 2: "Cách dùng" ý 5 trỏ họ CK-PLAN và `reviews/review-test-plan.md` (R2-13).
- Sửa ở v0.2 (cụm 8-0): mục 5.2 "Cỡ mẫu và số lần lặp", 6.1 "Giới hạn tác động lên hệ thống được test" (K-12; mục con để giữ số mục 1–12 của P); dòng HITL #0 ở mục 10 (quyết định chủ kit 30).
- Bài học đồ án W ([sources-core.md](sources-core.md) mục 2.8): hai dòng bản công khai và môi trường chạy test ở mục 2.1 (bài học 16); cổng ủy quyền ở mục 7 và 10 (bài học 18); mục "Lịch sử thay đổi", cách dùng ý 6 (bài học 15). Dòng **Nguồn** của mở đầu ghi K thay cho mã nguồn đã gỡ (chính sách nguồn ở [sources-core.md](sources-core.md) mục 5).
