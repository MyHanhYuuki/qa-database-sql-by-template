# Chuẩn tài liệu (doc-standard-core)

Quy ước trình bày file Markdown của đồ án và của kit: mở đầu, thân bài, nguồn, mã, file agent, sơ đồ, ghi file bằng script, ký hiệu, README thư mục, giọng văn.

- **Áp dụng cho**: mọi file md của đồ án và của kit
- **Máy kiểm**: máy kiểm tài liệu của topic; ở repo kit: `tools/check-kit.mjs`
- **Quy tắc liên quan**: C-29 đến C-34 ([rules-core.md](rules-core.md))
- **Nguồn**: nguồn P: `docs/chuan-mo-dau-tai-lieu.md` (mục 1–7); K (mục 8–14); W (mục 15)

## 1. Khung chung

```markdown
# <Tiêu đề giữ nguyên>

<Một câu: file này là gì, dùng để làm gì.>

- **<Nhãn 1>**: <giá trị ngắn>
- **<Nhãn 2>**: <giá trị ngắn>
- … (3 – 6 dòng)

## <Mục đầu tiên của nội dung>
```

Quy tắc:

1. **Một câu mô tả** (không dùng `>`), tối đa ~30 từ, nói file là gì và dùng vào việc gì.
2. **Khối số liệu chính**: 3 – 6 dòng `- **Nhãn**: giá trị`, mỗi dòng một ý, giá trị ngắn (số, mã, trạng thái, link). Ưu tiên nhãn trong bộ từ vựng ở mục 2.
3. **Tổng phần mở đầu ≤ ~80 từ** (đếm `wc -w`, không tính tiêu đề; máy kiểm của kit cho dung sai tới 85 từ rồi mới cảnh báo). Không có lịch sử, lý do, chi tiết phương pháp, ghi chú theo lần chạy.
4. **Không** dùng `>` blockquote, emoji, chữ in đậm cả câu trong phần mở đầu. `>` chỉ dùng trong thân tài liệu cho ghi chú dưới bảng.
5. **Không đổi tên heading có sẵn** (link `file.md#anchor` từ file khác, RTM trỏ tới `### BUG-xx: …`). Heading mới không được trùng tên heading có sẵn trong file.
6. **Không mất thông tin**: mọi thứ bỏ khỏi phần mở đầu được chuyển (viết gọn lại, giữ nguyên số liệu, mã, link) vào một mục `##` ở mục 3, hoặc vào mục có sẵn đúng chủ đề. Khi chuyển, sửa luôn câu dẫn chiếu kiểu "xem phần đầu `x.md`" ở file khác (trừ file review: biên bản giữ nguyên).
7. **Parser phải đọc như cũ**: không thêm dòng bắt đầu bằng `- **AC-n**:` ngoài mục AC, không thêm dòng bảng bắt đầu bằng `| BUG-xx` / `| [BUG-xx]`, không thêm heading `### BUG-xx:` ngoài bug report. Chạy máy kiểm tài liệu và script RTM của topic (đồ án mẫu: `npm run check:docs -- <feature>` và `npm run rtm -- <feature>`): số liệu `rtm.md` không đổi.
8. Giọng văn: tài liệu nghiệp vụ, trung tính. Không nhắc tới đối tượng đọc hay mục đích trình bày dự án. Quy tắc đầy đủ ở mục 15.

## 2. Bộ nhãn dùng chung

| Nhãn | Dùng cho |
|---|---|
| **Phạm vi** | feature / endpoint / màn hình / file được đề cập |
| **Trạng thái** | Open / đã chốt / đã duyệt ở HITL nào, ngày |
| **Kết quả** hoặc **Số liệu** | con số chính (số TC, Passed / Failed, số bug theo severity, số câu Open) |
| **Nguồn** | căn cứ: requirement, lần chạy, tài liệu API, ngày khám phá |
| **Liên quan** | 2 – 4 file đi trước / đi sau trong pipeline (link) |
| **Cập nhật** | ngày cập nhật cuối (tài liệu sống: `docs/`) |

## 3. Mục nhận phần chuyển xuống

| Mục | Nhận nội dung gì | Vị trí |
|---|---|---|
| `## Quy ước` | ký hiệu, ý nghĩa trạng thái / cột / mã cần để đọc bảng chính | ngay trước bảng chính (được phép đứng ngay sau phần mở đầu) |
| `## Phương pháp` | cách làm, cách kiểm, lần chạy, tái hiện, công cụ, số request | sau nội dung chính |
| `## Ghi chú` | quyết định, quy tắc áp dụng, lưu ý bảo mật, ghi chú lẻ | cuối file (trước `## Lịch sử thay đổi`) |
| `## Lịch sử thay đổi` | "sửa sau review…", chạy lại, bổ sung theo ngày; mỗi dòng: ngày, thay đổi, lý do (mục 15) | cuối cùng |

Tên mục cụ thể hơn được phép khi chủ đề rõ (vd `## Quy tắc biến thể và cấp số`, `## Thông tin lần chạy`, `## Môi trường và chuẩn bị chung`).

## 4. Mẫu theo loại file trong thư mục kết quả của feature

Thư mục kết quả của feature ở đồ án mẫu là `qa-runs/<feature>/`; topic khác đổi tên file theo pipeline của mình.

| File | Câu mô tả | Khối số liệu chính | Chuyển xuống |
|---|---|---|---|
| `requirement/requirement.md` | Ticket (mô phỏng) của nhóm chức năng / endpoint: user story, n AC, điểm chưa rõ | Loại · Sprint · Priority; Base URL hoặc màn hình; endpoint / màn hình (gọn); Phụ thuộc; Nguồn đặc tả | Danh sách endpoint đầy đủ → `## Endpoint` (hoặc `## Màn hình`); lưu ý bảo mật, nguồn đặc tả, "ticket mô phỏng" → `## Ghi chú` |
| `spec-review.md` | Phân tích yêu cầu của feature: tóm tắt, business rule, quan sát thực tế, ma trận, phạm vi test | Phạm vi (n endpoint / màn hình, n AC); Business rule BR-1 → BR-n; Quan sát O-01 → O-n (ngày khám phá); Viewpoint (in / out); Liên quan | Giữ `## Tóm tắt` như cũ |
| `q-and-a.md` | Phiếu hỏi đáp duy nhất của feature: ai hỏi, ai trả lời, ở HITL nào; chia theo màn hình / endpoint | Tổng hợp (dòng · câu · blocking · Answered / Open · tham chiếu); Chốt (HITL, ngày); Liên quan | Ý nghĩa trạng thái, cột "Loại", mã O / IMP / BUG / TVP, cột "Đề xuất" → `## Quy ước`; quy tắc chung không hỏi lại, bug không phụ thuộc câu trả lời → `## Quy tắc chung (không hỏi PO)`; "sửa sau review" → `## Lịch sử thay đổi` |
| `known-issues.md` | Bug và vấn đề thấy trong lúc phân tích, trước khi chạy test; mỗi bug phải có test bắt được | Bug (số lượng, dải BUG id, số trống tiếp theo); Severity (High / Medium / Low); Trạng thái (HITL xác nhận); Bước sau (`defects.md`); Nguồn | Quy tắc biến thể / số mới, số tạm → `## Quy tắc biến thể và cấp số`; ý nghĩa cột → câu dẫn dưới `## Bug đã biết…`; tóm tắt HITL → mục `## Quyết định HITL #n` có sẵn |
| `improvements.md` | Đề xuất cải tiến: không phải bug theo AC, gửi PO xem xét đưa vào backlog | Số đề xuất (IMP-01 → n, theo mức ưu tiên); Trạng thái (HITL chốt là cải tiến); Liên quan | Bảng chính → `## Danh sách đề xuất`; giải thích quyết định HITL → `## Ghi chú`; "sửa sau review" → `## Lịch sử thay đổi` |
| `test-data.md` | Danh mục dữ liệu test: mỗi TD-xx mô tả dữ liệu, giá trị và TC dùng nó | Mã dữ liệu (TD-01 → n, MSG-01 → n); Thông tin đăng nhập (chỉ tên biến môi trường); Expected theo HITL nào; Kiểm trên hệ thống thật (số lượt, ngày); Liên quan | Ký hiệu + quy tắc mật khẩu → `## Quy ước`; bảng chính → `## Danh mục dữ liệu`; nhật ký kiểm trên hệ thống thật → `## Kiểm lại trên API thật` (web: `## Kiểm lại trên trang thật`); chi tiết cài đặt chưa quan sát → `## Giá trị quan sát trên hệ thống` (mục 15) |
| `triage.md` | Báo cáo phân loại kết quả lần chạy chính thức `<run>` | Phạm vi (feature, loại lần chạy); Kết quả (TC, Passed / Failed, flaky, script-issue, bug mới); Môi trường (env, request, dọn dẹp); Quyết định (HITL #3); Nguồn (file run) | Lệnh, thời gian, tên lần chạy, thống kê teardown → `## Thông tin lần chạy` (sau `## Summary`) |
| `defects.md` | Bug report của các defect đã duyệt ở HITL #3; mỗi bug có bước tái hiện, mong đợi / thực tế, bằng chứng | Số bug + dải id; Severity; Priority; Trạng thái; Người báo / ngày; Bằng chứng (lần chạy + tái hiện độc lập); Liên quan | Môi trường, điều kiện trước, khối `bash` chuẩn bị, dữ liệu chung, tần suất → `## Môi trường và chuẩn bị chung` (ngay sau `## Tổng hợp`); lần chạy, evidence, tái hiện độc lập, biến thể mới → `## Phương pháp và bằng chứng`; ticket tạm, quan hệ biến thể với feature khác → `## Ghi chú` |
| `rtm.md` (sinh bởi script RTM của topic) | Do script in | Lần chạy; Nguồn | Không sửa tay |
| `evidence/README.md` (sinh bởi script evidence của topic) | Do script in | Tạo bởi; Số liệu; Nội dung; Che dữ liệu; Tái hiện độc lập | Không sửa tay |
| `reviews/review-*.md` | Biên bản review bước `<bước>` của feature `<mã>` | Ngày · Reviewer; Phạm vi (gọn, tên file); Kết luận + số phát hiện theo mức (Nghiêm trọng / Lớn / Nhỏ / Nghi ngờ, viết bằng chữ); Nguồn (gọn) | Danh sách phạm vi / nguồn đầy đủ, "Cách kiểm", "Tự đếm lại" → `## Phạm vi và cách kiểm`; câu "Tóm tắt" → `## Tóm tắt`; khối "Đã kiểm chứng, đạt" → `## Đã kiểm chứng, đạt (không cần sửa)`. **Không** sửa nội dung phát hiện, bảng xử lý, lượt 2 |

Nhãn số phát hiện của file review: `- **Số phát hiện**: Nghiêm trọng a, Lớn b, Nhỏ c, Nghi ngờ d`. Nghĩa từng mức: [pipeline-principles-core.md](pipeline-principles-core.md) mục 4.2.

## 5. Mẫu cho `docs/*.md`

Tên file là của đồ án mẫu; đồ án mới giữ vai của file, đặt tên theo quy ước của mình.

| File | Câu mô tả | Khối số liệu chính | Chuyển xuống |
|---|---|---|---|
| `tong-quan-du-an.md` | Hồ sơ dự án: mục đích, công cụ, tiến độ theo bài, số liệu nổi bật | Cập nhật; Phạm vi (hệ thống đã test, hai dòng bản công khai và môi trường chạy test theo mục 15); Số liệu (TC, bug, feature); Liên quan (kế hoạch kiểm thử, quy trình) | "Đọc file này đầu tiên", phân biệt với kế hoạch → `## Ghi chú` hoặc mục 1 |
| `ke-hoach-kiem-thu.md` (khung: [template-test-plan-core.md](template-test-plan-core.md)) | Kế hoạch kiểm thử: test cái gì, bằng cách nào, tiêu chí bắt đầu / dừng, ai quyết | Phiên bản · Ngày; Người duyệt · Trạng thái; Phạm vi (hệ thống); Khung (ISO/IEC/IEEE 29119-3, rút gọn); Liên quan (thuật ngữ) | "Thời điểm viết", phân biệt với hồ sơ dự án → `## Ghi chú` |
| Tài liệu quy trình, `mcp.md` | Giải thích quy trình / cấu hình, nêu nguồn chuẩn | Cập nhật; Nguồn chuẩn (luật gốc, khi lệch thì nguồn đúng); File đối chiếu; Phạm vi | Câu giải thích dài → mục 1 |
| `test-summary-report.md` (tiếng Anh ở đồ án mẫu; khung: [template-test-completion-report-core.md](template-test-completion-report-core.md)) | One sentence: what was tested, which results | Prepared by · Date; Scope (lessons, systems); Results (TC, Passed / Failed, bugs by severity); Source | Method notes → `## Notes` |
| `audit-*.md` | Biên bản rà soát `<chủ đề>` | Ngày; Phạm vi (file); Cách làm (chỉ đọc / có chạy); Kết luận + số | Chi tiết cách làm → `## Phương pháp` |
| `ai-log.md` (khuôn: [kickoff-checklist-core.md](kickoff-checklist-core.md) mục 5) | Nhật ký dùng AI: AI làm gì, sai ở đâu, kiểm soát thế nào | Công cụ; Số mục; Cách ghi (mỗi mục: việc, sai sót, kiểm chứng) | Mục đích dài → `## Ghi chú` |
| `thuat-ngu.md` | Bảng tra thuật ngữ của dự án, theo nhóm | Số nhóm; Cách đọc (nghĩa ngắn + ví dụ trong dự án) | – |

## 6. Mẫu cho `docs/learning/NN-*.md`

Chỉ dùng khi đồ án có ghi chú học (C-34).

```markdown
# Bài N: <tên>

<Một câu: bài này làm gì, trên chức năng / ticket nào.>

- **Bước pipeline**: [n] <agent> (+ HITL nếu có)
- **Chức năng thực hành**: <ticket> `<feature>`
- **Kết quả**: <2 – 4 link file kết quả>
- **Review**: <link review>
```

Sau đó vào khung bài học (C-34): Tại sao học · Ngoài thực tế · Làm mẫu → giải thích → tự làm · Lỗi hay gặp · Checklist · Câu hỏi liên quan. Danh sách việc dài (vd Bài 11 "làm 6 việc") chuyển thành mục `## Nội dung bài` ngay sau phần mở đầu. Bài 0, Bài 1 (không gắn chức năng): chỉ câu mô tả + 1 – 2 dòng (Áp dụng cho, Cách dùng).

## 7. Trình bày thân bài

Thân bài phải đọc lướt được: mỗi ý một dòng, có xuống dòng, lùi lề, tô đậm đúng chỗ. Chỉ sửa cách trình bày thì **không đổi chữ** nào.

Quy tắc:

1. **Một ý, một dòng.** Dòng văn xuôi không quá ~300 ký tự (2 – 3 câu). Dài hơn thì tách thành danh sách.
2. **Từ 3 ý cùng loại trở lên thì dùng danh sách**, mỗi ý một dòng:
   - bước làm theo thứ tự: `1.` `2.` `3.`;
   - ý ngang hàng (kết quả từng bước, từng TC, từng biến thể): `-`.
   - Không viết `1. … · 2. … · 3. …` hay `Bước 3: … Bước 4: …` liền trong một dòng. Dấu ` · ` chỉ để nối link hoặc mã ngắn (`[TC-004] · [TC-005]`).
3. **Khối có nhãn cách nhau 1 dòng trống.** Hai dòng `**Nhãn**: …` liền nhau (hoặc ngay sau dòng cuối của danh sách) bị Markdown gộp thành **một đoạn**. Nhãn đứng riêng một dòng khi nội dung bên dưới là danh sách.
4. **Ý con lùi lề** 2 – 3 dấu cách dưới ý cha. Không lồng quá 2 cấp.
5. **Tô đậm có chọn lọc**: số liệu, mã lỗi, kết luận chính ("không gửi", **13/13**), 1 – 2 cụm mỗi ý. Không tô cả câu, không cắt cụm tô đậm qua 2 dòng.
6. **Bảng**: ô không quá ~300 ký tự. Chi tiết dài đưa xuống dưới bảng thành danh sách, không dùng `<br>`.
7. **Lệnh dài** (`curl`…): để trong khối ` ```bash `, hoặc là một ý riêng trong danh sách.

Mẫu (bug report, trích BUG-41 trong `defects.md` của feature booking API ở đồ án mẫu):

| Sai: một dòng, ba ý | Đúng: nhãn + danh sách |
|---|---|
| `**Thực tế**: bước 1 → 4: 13/13 request trả HTTP 500, … Bước 5: [] (…). Đối chứng PUT … trả 400 Bad Request.` | `**Thực tế**:` rồi 3 dòng `- Bước 1 → 4: …`, `- Bước 5: …`, `- Đối chứng PUT …` |

Kiểm:

- **Máy**: máy kiểm tài liệu của topic (đồ án mẫu: `npm run check:docs`, kiểm tra 11 "Trình bày thân bài", chỉ cảnh báo, không chặn CI) báo dòng văn xuôi > 400 ký tự, danh sách viết liền (≥ 3 bước / ý đánh số trong một dòng > 200 ký tự), khối `**Nhãn**` dính dòng trước. Phạm vi ở đồ án mẫu: `qa-runs/<feature>/` (trừ `reviews/`, `evidence/`, `rtm.md`), `docs/`, `README.md`, `CLAUDE.md`.
- **Không đổi chữ**: so bản cũ với bản mới sau khi bỏ khoảng trắng, dấu đầu dòng, `**`, ` · `, dấu câu cuối ý: phải giống hệt. RTM sinh lại không đổi.
- **Chưa áp dụng** ở đồ án mẫu: `reviews/` (biên bản theo ngày, giữ nguyên), `evidence/bugs/*/manual/README.md` (do script tái hiện sinh, đổi ở lần chạy lại sau), `.claude/`.

## 8. Nguồn và hiệu lực

- **Mã nguồn**: P, L, O, K, B định nghĩa một lần ở [sources-core.md](sources-core.md) mục 1, kèm commit của từng nguồn lúc hợp nhất.
- **Hiệu lực**:
  - **Bắt buộc**: nguồn P hoặc L (đã chạy ở đồ án thật), hoặc quyết định của chủ kit (K).
  - **Nguồn B** (đồ án đang chạy, chưa đóng): Bắt buộc khi dòng **Nguồn** trỏ được hồ sơ cổng của B (`approvals/`, `reviews/`), còn lại Khuyến nghị; không có nhãn hiệu lực thứ ba; B đóng đợt thì nâng mức, ghi `CHANGELOG.md` của kit (quyết định chủ kit 25).
  - **Khuyến nghị**: chỉ có nguồn O hoặc ý của kit chưa chạy thật, hoặc đề xuất soát chưa được chủ kit chốt. Agent làm theo khi điều kiện áp dụng có mặt; bỏ qua thì ghi lý do trong file đầu ra của bước.
  - Quy tắc bắt buộc chỉ gồm thứ đã dùng thật ở đồ án; thực hành từ nguồn ngoài vào với nhãn Khuyến nghị cho tới khi một đồ án dùng thật.
- **Cách ghi nguồn theo loại nội dung**:
  - Quy tắc và bài học (khối có mã): một dòng `- **Nguồn**: P CLAUDE.md "Quy ước viết test"; L R18; lời dặn 6`. Đây cũng là chỗ ghi mã gốc.
  - Văn xuôi, agent, hướng dẫn: không gắn nhãn từng câu. Cuối file có mục `## Nguồn` liệt kê theo mục, ví dụ "Mục 2–5: nguồn P: `.claude/agents/executor.md` nguyên văn trừ …; mục 6: L …".
  - Câu từ nguồn O hoặc ý của kit chen vào văn bản nguyên văn của P: gắn nhãn cuối câu `(Khuyến nghị; O: playwright.dev/docs/auth)`, để người đọc thấy ngay phần chưa chạy thật.
- **Bố cục**: bài chia theo chủ đề, không theo nguồn; không dùng tiêu đề kiểu "Nguồn X1", "Nguồn bổ sung".
- **Tài liệu ngoài không có giấy phép rõ ràng**: chỉ lấy ý, viết lại bằng lời của kit, không trích dẫn ([sources-core.md](sources-core.md) mục 5). **Nguồn O**: diễn giải, trích ngắn có ghi mục; ISTQB, ISO chỉ dẫn mục, không chép bảng.
- **Mã của chuẩn ngoài** (OWASP, WSTG, ASVS, CVSS, CWE, mục hướng dẫn của cửa hàng ứng dụng): ghi kèm năm hay phiên bản đúng dạng của chuẩn (`API1:2023`, `LLM01:2026`), lấy từ trang chính thức, ghi ngày đọc; không lấy số mục từ nguồn phụ hay trí nhớ; chưa đọc được trang chính thức thì ghi Nghi ngờ kèm cách kiểm. Không dùng mã chuẩn làm mã của kit. (Khuyến nghị; K-05; LC-20)
- **Đường dẫn và link**:
  - Trong file sẽ copy vào `docs/qa-kit/`: link chỉ trỏ tới file cùng thư mục, bằng tên trần (`[rules-core.md](rules-core.md)`).
  - Đường dẫn trong đồ án (`qa-runs/<feature>/`, `tests/`, `.claude/agents/`) viết dạng mã trong dấu \`…\`, không làm link.
  - Trong agent và orchestrator (nằm ở `.claude/`): tài liệu kit ghi dạng `docs/qa-kit/rules-core.md`, không làm link.
  - Không link tới repo nguồn hay thư mục riêng của đồ án mẫu; nguồn ghi bằng chữ ở dòng **Nguồn**. Ngoại lệ: [sources-core.md](sources-core.md) có URL repo công khai và tài liệu chính thức.
  - File core không link tới file của một topic cụ thể; ghi dạng chữ `rules-<topic>.md`.
- **Chi tiết riêng của đồ án mẫu** (SauceDemo, Restful Booker, `RB_*`, `@bad-login`, `BUG-61`, ngày chốt quyết định): là quy tắc thì viết dạng chung, chi tiết cũ giữ làm "Ví dụ (đồ án mẫu)"; là lý do thì giữ (bằng chứng quy tắc đã qua thực tế); không xoá con số thật (231 TC, 57 bug, 1015 request).

## 9. Mã định danh

| Loại | Mã | Ví dụ | Thứ tự số |
|---|---|---|---|
| Quy tắc core | `C-nn` | `C-07` | v0.1: theo thứ tự mục trong file; về sau: số trống tiếp theo (luật số dưới bảng) |
| Quy tắc topic | `PW-nn` (topic `web-api-playwright`) | `PW-03` | như trên |
| Bài học core | `LC-nn` | `LC-05` | theo ngày xảy ra |
| Bài học topic | `LPW-nn` | `LPW-02` | theo ngày xảy ra |
| Mục checklist | `CK-<bước>-nn` | `CK-KICKOFF-03` (mở đồ án), `CK-CLOSE-02` (đóng đồ án) | theo thứ tự trong checklist |
| Lời dặn | "lời dặn 1–12" | lời dặn 4 | bộ đóng 12 mục, giữ số gốc |
| Quy tắc, bài học của topic v0.2 | `SEC-` / `LSEC-` (`security-web-api`), `PF-` / `LPF-` (`performance-k6`), `DB-` / `LDB-` (`database-sql`), `MOB-` / `LMOB-` (`mobile-appium`), `AI-` / `LAI-` (`ai-chatbot-llm`); ghi ở nhãn **Mã topic** của pipeline | `SEC-03`, `LPF-01` | như quy tắc, bài học core; mỗi topic bắt đầu từ `-01` |
| Topic sau | mã viết tắt 2–3 chữ ghi trong pipeline của topic; bài học thêm chữ `L` phía trước | `XY-nn`, `LXY-nn` | |

- **Luật số** (nơi duy nhất; file khác trỏ về đây; Bắt buộc, quyết định chủ kit 33):
  - mã mới lấy số trống tiếp theo; không đổi số, không dùng lại số, không chèn;
  - "không chèn" nói về **số**: không chen một số vào giữa dải đã cấp, không đánh lại số;
  - **vị trí** của khối mới theo chủ đề: khối đặt ở mục hợp nội dung, nên số trong một file có thể không liền thứ tự (vd PW-39 đặt sau PW-20);
  - quy tắc bỏ thì để khối với dòng `- **Trạng thái**: đã bỏ ở vX.Y, lý do`.
- Không dùng `LLM-` làm tiền tố của kit (trùng mã OWASP `LLM01:2026`); không dùng `PERF-` (4 chữ).
- **Họ checklist của qa-reviewer** (G-13):
  - họ chung ở agent qa-reviewer (`CK-PLAN`, `CK-REQ`, `CK-TD`, `CK-HITL`, `CK-TI`, `CK-DEF`, `CK-RT`, `CK-FINAL`, `CK-CR`, `CK-CI`, họ tiếp nhận `CK-INT`); họ riêng của topic ở `checklist-<topic>.md` của topic;
  - mục cũ chuyển sang file topic giữ nguyên mã; ngoại lệ chỉ ở `web-api-playwright` (họ `CK-SG`, `CK-EXEC`, `CK-HEAL`, `CK-API` nằm ở `checklist-web-api-playwright.md`);
  - topic mới chỉ dùng họ riêng, chữ in hoa, không trùng họ chung và không trùng họ của topic khác (`CK-SCOPE`, `CK-PFSG`…); không thêm mục vào họ chung; `CK-RT` là "test lại", không dùng cho red team.
- Không tạo bảng đối chiếu riêng trong từng file; dòng **Nguồn** là chỗ ghi mã gốc (R1–R31, lời dặn n, ai-log #n, L-n của qa-reviewer). Bảng tổng ở [sources-core.md](sources-core.md) mục 2.
- Bài học gộp: một sự cố một mã.
- Mã của sản phẩm trong đồ án (`AC-n`, `TVP-xxx`, `TC-xxx`, `Qn`, `O-xx`, `IMP-xx`, `TD-xx`, `BUG-xx`) ghi ở `pipeline-<topic>.md` mục "Bắt đầu feature mới"; mã chung mọi topic: `RN-nn` (ghi chú của người yêu cầu, ở `intake.md`, [template-intake-core.md](template-intake-core.md)).
- Tài liệu chỗ khác chỉ trỏ bằng mã hoặc tên file + mục, không chép lại câu; agent được chép lại quy tắc cần ngay lúc làm, dòng chép ghi mã (vd "Không sửa expected để che bug (PW-nn)").
- **Trích dẫn bằng chứng** trong review, triage, bug report (Khuyến nghị; ADD-02 bản QA sửa):
  - giữ dạng `file:dòng` hoặc ID (nguyên tắc "Không tin, phải kiểm" của qa-reviewer); thêm nhãn `- **Phiên bản soát**: <sha7>` ở đầu file review (repo chưa có commit: `trước commit đầu`; S bài học 20);
  - khi trỏ code, ghi thêm mốc bền (TC id, tên test, `file :: tên hàm`) vì sửa file là số dòng lệch;
  - bên sửa không tìm thấy chỗ được trỏ thì tìm theo mốc bền trước, không kết luận "không có lỗi".

## 10. File định nghĩa agent

```markdown
---
name: <tên, trùng tên file>
description: <nguyên văn nguồn P>
tools: <nguyên văn nguồn P, quyền tối thiểu>
---

# Agent <tên>

<1 câu: agent làm gì trong pipeline.>

- **Dùng khi**: …
- **Không dùng khi**: …
- **Pipeline**: `pipeline-<topic>.md`, bước n
- **Kỹ thuật**: …
- **Quyền ghi**: … (file nào được tạo / sửa; không có Bash thì ghi rõ)

## Phạm vi sử dụng
- **Hoạt động ISTQB**: …
- **Điều kiện vào**: … (khi có)
- **Đầu vào → Đầu ra**: …
- **Xong khi**: …
- **Không được**: …
- **Người soát**: qa-reviewer (`reviews/review-<bước>.md`, checklist CK-<bước>), rồi cổng kế tiếp
- **Tra mã**: `C-` ở `docs/qa-kit/rules-core.md`, `<mã topic>-` ở `docs/qa-kit/rules-<topic>.md`, `LC-` / `L<mã topic>-` ở `docs/qa-kit/lessons-learned-*.md`
- **Nguồn**: …

## Vai trò
<Đoạn "Bạn là …" nguyên văn P>

## Đầu vào
… (thân bài nguyên văn P, chỉ đổi theo mục 8 "Đường dẫn và link")

## Phụ lục: … (nếu có ý từ L, O)

## Nguồn
- Thân bài: nguồn P: `.claude/agents/<tên>.md` (`867d71c`), nguyên văn trừ: …
- Phụ lục: L … / O …
```

- Thứ tự cố định: frontmatter → `# Agent <tên>` + câu mô tả + 5 nhãn đầu → `## Phạm vi sử dụng` → `## Vai trò` → thân bài nguyên văn P → `## Nguồn`. Nhãn đầu thay chú thích HTML của bản gom; khối `## Phạm vi sử dụng` giữ các trường phạm vi.
- Nhãn **Tra mã** chỉ nơi tra các mã quy tắc và bài học mà thân bài trích (agent không đọc hết `docs/qa-kit/`), ghi đường dẫn dạng `docs/qa-kit/<file>`.
- Agent gắn với một công cụ mang hậu tố tên công cụ (`script-gen-playwright`, `executor-playwright`, `healer-playwright`); agent không gắn công cụ giữ tên (quyết định chủ kit 7).
- Không thêm `model:` vào frontmatter ở v0.1; gợi ý model ở [pipeline-principles-core.md](pipeline-principles-core.md) mục 1.2.
- Đường dẫn tài liệu kit trong agent viết `docs/qa-kit/<file>`.
- Ngân sách độ dài (soát PM v0.1 SP-15):
  - **thân bài** của agent (từ `## Vai trò` tới trước `## Nguồn`; lệnh điều phối: từ mục `##` đầu tiên tới trước `## Nguồn`) không dài hơn thân bài bản P (từ mục `##` đầu tiên tới hết file P) quá 20% số dòng; agent đã được người dùng duyệt vượt ngưỡng thì có trần riêng ghi ở máy kiểm của kit (chỉ ở kit), vượt trần lại cảnh báo (SP-23);
  - khối đầu bắt buộc (frontmatter, mở đầu, `## Phạm vi sử dụng`) đo riêng, tối đa khoảng 30 dòng;
  - phần thân vượt ngân sách chuyển sang `rules-*` hay `guide-*` và trỏ mã, nhưng không cắt câu nguyên văn P hay nội dung đã nhận (quyết định chủ kit 1).
  - Lý do: agent được nạp vào ngữ cảnh mỗi lần gọi.
- Các trường phạm vi (hoạt động ISTQB, điều kiện vào, đầu vào → đầu ra, xong khi, không được, người soát) đặt ở mục `## Phạm vi sử dụng` ngay sau phần mở đầu, không vượt 6 nhãn ở phần mở đầu. (Khuyến nghị; K soát QA v0.1)

## 11. Sơ đồ

- **Mermaid trong file md là nguồn chuẩn duy nhất**; GitHub hiển thị trực tiếp. Không giữ bản HTML song song (quyết định chủ kit 12).
- **Hình khối**: chữ nhật = agent theo bước hoặc orchestrator; bo tròn `([…])` = agent soát / máy kiểm; hình thoi `{…}` = người duyệt hoặc rẽ nhánh do người quyết; lục giác `{{…}}` = rẽ nhánh do orchestrator, agent hay script quyết (vd luật trước lần chạy chính thức); hình bình hành `[/…/]` = file; subgraph = nhóm hoặc tầng (kit, đồ án, đợt).
- **Màu**: mọi flowchart khai báo đủ 4 dòng `classDef` dưới đây, không dùng theme riêng. Màu chỉ phụ trợ; hình khối mang nghĩa.
  ```
  classDef agent fill:#E1F5EE,stroke:#1D9E75,color:#1b1b1b
  classDef review fill:#E8E6FA,stroke:#6a5fc9,color:#1b1b1b
  classDef human fill:#FAEEDA,stroke:#BA7517,color:#1b1b1b
  classDef file fill:#FAECE7,stroke:#D85A30,color:#1b1b1b
  ```
- **Cạnh**: mũi tên liền = luồng chính; `-.->` = tuỳ chọn hoặc vòng phản hồi; nhãn cạnh là động từ ngắn trong ngoặc kép.
- **Mã nút**: 2–4 chữ in hoa, duy nhất trong sơ đồ (`TD`, `TI`, `H1`); nhãn trong ngoặc kép, tối đa 2 dòng (`<br/>`), tên agent đúng tên file, bước đánh số `[n]`.
- **Một sơ đồ một ý**, tối đa khoảng 20 nút; chiều `TD` cho luồng, `LR` cho bản đồ.
- Trước sơ đồ: 1 câu nói sơ đồ cho thấy gì + câu chú giải hình khối; sau sơ đồ: 2–4 gạch đầu dòng "Đọc sơ đồ".
- Chỉ dùng loại GitHub hiển thị chắc: `flowchart`, `sequenceDiagram`, `stateDiagram-v2`; thêm `classDiagram` cho sơ đồ lớp của code (Page Object, fixture). Không emoji, không HTML ngoài `<br/>`. (`classDiagram`: soát PM v0.1 SP-13)
- Sơ đồ nằm trong file nói về ý đó, không có thư mục sơ đồ riêng; khi copy sang đồ án, sơ đồ đi theo file.
- Sơ đồ của README thư mục (mục 14) theo cùng quy ước; README chỉ vẽ quan hệ giữa file, không vẽ lại sơ đồ đã có ở file khác mà trỏ tới file đó. README của topic thêm hai sơ đồ chuẩn: `## Agent của topic` (agent theo bước, khớp bảng vai của pipeline) và `## Cấu trúc vận hành` (những gì chạy trên máy khi chạy thật); khuôn ở `topics/README.md` của kit.
- Sơ đồ của core: bản đồ vai và vòng của một bước ([pipeline-principles-core.md](pipeline-principles-core.md) mục 1, 4), mở đồ án ([kickoff-checklist-core.md](kickoff-checklist-core.md)), vòng đưa bài học về kit ([lessons-learned-core.md](lessons-learned-core.md) mục 3). Sơ đồ pipeline của topic ở `pipeline-<topic>.md`.

## 12. Ghi file bằng script

- Mục này Bắt buộc: lỗi CRLF và `\n` đã lặp ở đồ án thứ hai (LPW-15, LC-17, nguồn B ai-log #4, #8; [lessons-learned-core.md](lessons-learned-core.md) mục 3.3).
- File văn bản lưu **LF**, không CRLF (đồ án mẫu: `.gitattributes` có `* text=auto eol=lf`).
- Ghi hay sửa file bằng script thì **đọc lại file ngay sau khi ghi**; script in "ok" chưa chắc đã làm đúng.
- Chữ có ký hiệu thoát (gạch chéo ngược, `\n`, `\r`, `|` trong regex, `:` trong YAML) ghi bằng công cụ sửa chính xác (Edit), không nhét vào template literal hay chuỗi regex của script.
- Không để ký hiệu `\n` thành xuống dòng thật trong dòng bảng; review tài liệu thì tìm dòng bảng bị cắt và số dấu `` ` `` lẻ.
- File cấu hình (YAML của workflow) phân tích bằng thư viện trước khi push.
- Công cụ "im lặng ghi sai" nguy hiểm hơn công cụ báo lỗi: ưu tiên script dừng khi không thấy dòng cần sửa hoặc ô đã có chữ.

## 13. Ký hiệu và nhãn

- Không dùng emoji trang trí trong tài liệu (tiêu đề, khung bài học, báo tiến độ).
- Mức phát hiện của review viết bằng chữ: Nghiêm trọng, Lớn, Nhỏ, Nghi ngờ; điểm đã kiểm ghi "Đã kiểm chứng". Không dùng ký hiệu màu cho mức (quyết định chủ kit 8).
- Ký hiệu có chức năng được giữ: ✅ ❌ ⚠️ trong checklist và bảng "Xử lý sau review", ký hiệu do script in ra.
- Báo tiến độ dùng nhãn chữ: Đã xong, Đang làm, Sắp làm, Cần người dùng quyết (C-27).
- Kết luận của file review viết bằng chữ: Đạt, Cần sửa, Phải làm lại.

## 14. README của thư mục

Mỗi thư mục của kit có `README.md` nói thư mục chứa gì và nối với thư mục khác thế nào (quyết định chủ kit 22).

- **Khung**: mở đầu theo mục 1 → `## Mục tiêu` → `## File` (bảng) → `## Liên hệ với thư mục khác` → sơ đồ khi giúp hiểu (mục 11) → `## Nguồn` khi có.
- **Bảng file**: cột đầu tên `File`, mỗi dòng một file (hoặc thư mục con `tên/`) viết trong dấu \`…\`, đường dẫn tính từ thư mục của README; các cột sau: là gì, dùng khi nào, ai đọc, ai ghi. Máy kiểm của kit so bảng này với file thật.
- **Copy sang đồ án** (bảng copy ở [kickoff-checklist-core.md](kickoff-checklist-core.md) mục 2):
  - README của `agents/`, `commands/`, `core/`, `topics/<topic>/`, `topics/<topic>/starter/` đổi tên thành `docs/qa-kit/readme-agents.md`, `readme-commands.md`, `readme-core.md`, `readme-<topic>.md`, `readme-starter-<topic>.md`;
  - README của `topics/`, `tools/`, `reviews/` chỉ ở kit;
  - không đặt README trong `.claude/agents/` hay `.claude/commands/` của đồ án.
- **Link đúng ở cả hai chỗ**: README được copy chỉ làm link Markdown tới file **cùng thư mục mà sau khi copy vẫn nằm cùng `docs/qa-kit/`** (README của `core/` link file core, README của topic link file md của topic), bằng tên trần. Mọi file khác (agent, lệnh, code mẫu, file của thư mục khác) ghi tên trong dấu \`…\`, không làm link. README chỉ ở kit được dùng đường dẫn tương đối trong kit.
- **Bản đồ của đồ án**: `docs/qa-kit/README.md` sinh lúc mở đồ án từ khung `template-qa-kit-map-core.md` (khung không copy giữ tên).

## 15. Giọng văn của tài liệu

Tài liệu của đồ án là hồ sơ nghiệp vụ: người trong đội hay người đọc chuyên môn đọc, hiểu và chia sẻ được mà không cần biết pipeline hay cuộc trao đổi đã tạo ra nó. Tài liệu viết như lời nhắc, xen lịch sử các bước hay dày mã nội bộ thì chỉ người viết đọc được. (Khuyến nghị; W bài học 15, 16)

- **Áp dụng cho**: file kết quả của feature, `intake.md`, kế hoạch test, báo cáo hoàn tất, README và `docs/` của đồ án (trừ `docs/qa-kit/`); ở kit: khung `template-*` (tài liệu của đồ án dựng từ đó).
- **Không áp dụng cho**: file agent, lệnh điều phối, `CLAUDE.md` (lời dặn cho agent); biên bản ở `reviews/` (giữ nguyên theo ngày); README, file core và file topic khác của kit (danh mục quy tắc tra theo mã, mã nguồn tra ở `sources-core.md`; theo mục 1–14).
- Máy kiểm vẫn cảnh báo chữ hẹn theo bước ở mọi file copy vào `docs/qa-kit/` (K20 của kit), để máy kiểm tài liệu của đồ án không cảnh báo từ ngày đầu.

Quy tắc:

1. **Trình bày sự thật, không nhắc việc.** Thân bài ghi định nghĩa, giá trị đã biết, quy tắc kèm lý do. Câu nhắc ("nhớ kiểm lại", "đọc sau"), việc phải làm tiếp và lời dặn agent không ghi vào tài liệu; lời dặn agent chỉ nằm ở file agent, lệnh điều phối và `CLAUDE.md`.
2. **Thân bài là trạng thái hiện tại.** Giá trị chưa biết ghi bằng trạng thái ở đúng chỗ của nó, không ghi tên bước sẽ điền.
   - Ví dụ: chi tiết cài đặt chưa quan sát nằm ở mục `## Giá trị quan sát trên hệ thống` của `test-data.md`; cột Trạng thái nhận `Chưa quan sát` hoặc `Đã quan sát` kèm căn cứ (`O-xx`, lần chạy, ngày).
   - Diễn biến (sửa sau review, chạy lại, đổi quyết định) vào mục `## Lịch sử thay đổi` ở cuối file (mục 3); mỗi dòng: ngày, thay đổi, lý do.
3. **Mã nội bộ giải thích ở lần đầu.** Mã quy tắc, bài học, checklist (`C-nn`, `PW-nn`, `CK-…`) lần đầu xuất hiện trong một tài liệu đi kèm vài chữ nói nội dung. Một câu không xếp quá hai mã liền nhau; cần nhiều mã thì đưa vào cột hay dòng **Căn cứ** riêng. Mã sản phẩm của feature (`AC-n`, `TC-xxx`, `BUG-xx`) đã giải thích ở `## Quy ước` thì dùng thẳng.
4. **Câu đầy đủ, giọng trung tính**: có chủ ngữ, không lối nói chuyện, không xưng hô ("mình", "bạn"), không viết tắt kiểu ghi chú.
5. **Tiêu đề nói nội dung, mỗi ý một dòng** (mục 7).
6. **Hệ thống được test nêu bằng hai dòng tách bạch** ở mọi tài liệu giới thiệu hệ thống cho người đọc (README của đồ án, `intake.md`, kế hoạch test, báo cáo hoàn tất), vì người đọc không mở được địa chỉ cục bộ:
   - **Bản công khai để tham khảo**: link công khai của cùng phiên bản; không có thì repo nguồn; không có cả hai thì ghi "Không có".
   - **Môi trường chạy test**: nơi test thật sự chạy; khác bản công khai thì ghi lý do (vd tránh tác động lên hệ thống dùng chung, cần dữ liệu đặt lại được).

Mẫu:

| Không đạt: ghi chú, nhắc việc | Đạt: trình bày cho đội |
|---|---|
| `Token lưu ở đâu thì đợi lúc viết code đọc lại rồi sửa TC-007 (PW-42, LPW-19, CK-SG-16).` | Dòng của bảng "Giá trị quan sát trên hệ thống": `Nơi lưu token phiên` · `Chưa quan sát` · `TC-007 kiểm hành vi đăng nhập, không phụ thuộc nơi lưu`. Căn cứ ghi một lần: test case không đoán chi tiết cài đặt chưa quan sát (PW-42). |
| `TC-005 sửa lại sau review lượt 2 vì reviewer thấy expected hẹp, giờ nhận cả 400.` | Thân bài: `Kết quả mong đợi: HTTP 400 hoặc danh sách rỗng (câu trả lời Q4).` Mục "Lịch sử thay đổi": `2026-12-10` · `TC-005 nhận cả hai kết quả` · `khớp câu trả lời Q4, theo review test-impl`. |

Kiểm:

- **Người**: qa-reviewer ở review cuối (CK-FINAL-05).
- **Máy**: máy kiểm tài liệu của topic cảnh báo câu hẹn theo số bước ngoài mục "Lịch sử thay đổi" (đồ án mẫu: `npm run check:docs`, kiểm tra 11, chỉ cảnh báo); ở repo kit, `tools/check-kit.mjs` K24 báo Lỗi khi câu đó nằm trong khung tài liệu, file agent hay lệnh điều phối.

## Nguồn

- Mục 14: quyết định chủ kit 22 (nguồn K).
- Mục 9 "Luật số": quyết định chủ kit 33 (soát bài học W, RW-10).
- Mục 1–7: nguồn P: `docs/chuan-mo-dau-tai-lieu.md` (commit `867d71c`), nguyên văn trừ: tiêu đề và phần mở đầu của file (viết lại cho kit); đường dẫn, lệnh của đồ án mẫu đổi thành dạng chung kèm "đồ án mẫu"; link tới `qa-runs/` đổi thành chữ; mức review ở mục 4 đổi sang chữ (quyết định chủ kit 8); khung bài học ở mục 6 bỏ biểu tượng.
- Mục 8, 9, 11: hướng dẫn hợp nhất v0.1 của PM (mục 2.2–2.7, 5.2) và quyết định chủ kit 5, 12, 13 (nguồn K); 4 dòng `classDef` từ nguồn P: `docs/ai-agent-workflow.md` mục 2.
- Mục 10: chuẩn file agent của hướng dẫn hợp nhất v0.1 (nguồn K); quyết định chủ kit 7.
- Mục 12: P ai-log #15, #22, #19; P qa-reviewer L21 (LC-12, LC-17, LPW-15); lần lặp ở nguồn B ai-log #4, #8.
- Sửa ở v0.2 (cụm 8-0): mục 8 nguồn B (quyết định chủ kit 25), mã chuẩn ngoài (K-05); mục 9 tiền tố topic v0.2 (G-01, hướng dẫn PM v0.2 mục 1.5), họ checklist (G-13), `RN-nn` (đề xuất tiếp nhận của PM, quyết định chủ kit 30).
- Mục 13: quyết định chủ kit 8, 13; nguồn P: `docs/ke-hoach-kiem-thu.md` mục 10 (nhãn tiến độ bằng chữ).
- Mục 9 ý cuối: ADD-02 theo kết luận soát QA.
- Mục 15: bài học 15, 16 của đồ án W ([sources-core.md](sources-core.md) mục 2.8); viết bằng lời của kit, mẫu không đạt / đạt là ví dụ dựng lại, không chép từ đồ án.
