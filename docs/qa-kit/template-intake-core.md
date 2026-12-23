# Khung phiếu tiếp nhận (template-intake-core)

Khung trống của `intake.md` và của phiếu câu hỏi `q-and-a.md`: lời yêu cầu, tài liệu đã đọc, phạm vi, đích được phép, ghi chú, xung đột, câu hỏi, để người duyệt chốt ở HITL #0.

- **Ai điền**: agent `intake` ở bước `[0a]`; người duyệt chốt ở HITL #0
- **Nơi lưu**: thư mục kết quả của feature (topic `web-api-playwright`: `qa-runs/<feature>/intake.md`)
- **Luật của cổng**: [pipeline-principles-core.md](pipeline-principles-core.md) mục 3.2
- **Nguồn**: K quyết định chủ kit 30, 32; đề xuất tiếp nhận của PM mục 2.5

## Cách dùng

1. Copy khối "Khung" vào `intake.md` của feature; mở đầu file theo [doc-standard-core.md](doc-standard-core.md) mục 1; bỏ dấu `<…>` khi điền.
2. Mọi ô có nguồn (file + mục hoặc dòng, hay "lời yêu cầu") hoặc nhãn `Giả định` (kèm đề xuất) hay `Thiếu`; không tự trả lời thay người (C-18).
3. Câu hỏi không ở file này: ghi vào `q-and-a.md` mục "Tiếp nhận" theo "Khung q-and-a.md" dưới đây; bước `[1]` ghi tiếp vào cùng phiếu, cùng cột (C-19).
4. Tài khoản chỉ ghi tên và vai; mật khẩu, token chỉ ở `.env` (C-39). Tên tài khoản có thể là email demo công khai; email đó vào danh sách email được phép của đồ án để máy kiểm riêng tư không chặn (topic `web-api-playwright`: `allowedEmails` của `qa-targets.json`).
5. Tài liệu nguồn có bí mật: không chép, ghi "file + mục có bí mật", đề xuất tên biến; ghi vào rủi ro dự án là bí mật đã lộ, đề xuất thu hồi hoặc đổi, nêu trong phiếu HITL #0 ([pipeline-principles-core.md](pipeline-principles-core.md) mục 3.2).
6. Một yêu cầu trải nhiều topic: mỗi topic một `intake.md`, người duyệt chọn thứ tự.
7. Viết theo giọng văn ở [doc-standard-core.md](doc-standard-core.md) mục 15: ô chưa biết ghi `Thiếu` hay `Giả định`, không ghi bước sẽ điền; thay đổi sau HITL #0 ghi ở mục "Lịch sử thay đổi".
8. Cổng được ủy quyền cho agent (HITL #0, kể cả bổ sung, #1, #2, #3): dòng mốc dạng câu chỉ ghi "ủy quyền cho <agent>, xem bảng Cổng ủy quyền", mốc dạng giá trị (cột `status`) giữ giá trị; người được ủy quyền, phạm vi, ngày, hạn và ngày xác nhận của chủ đồ án ghi ở bảng "Cổng ủy quyền" cuối `q-and-a.md` ([pipeline-principles-core.md](pipeline-principles-core.md) mục 3); không có cổng ủy quyền thì bảng ghi "Không có".
9. Thông tin môi trường lúc tiếp nhận (phiên bản, hệ thống có chạy không) chỉ đọc từ nguồn không gửi request tới đích: tài liệu, lệnh quản lý container (`docker ps`, `docker image inspect` đọc nhãn và digest của ảnh). Ô chỉ đọc được bằng request tới đích (phiên bản do hệ thống trả về) ghi `Thiếu` và đọc sau HITL #0 (C-47). (Khuyến nghị; S bài học 16)
10. `intake.md` viết trước khi copy kit nhưng là file của đồ án: nguồn là tài liệu của kit thì ghi tên file sẽ có ở `docs/qa-kit/` của đồ án (vd `docs/qa-kit/setup-env-<topic>.md` mục 1); không ghi commit của kit, đường dẫn trong repo kit hay file chỉ có ở kit (`AGENTS.md`, `BACKLOG.md`, `CHANGELOG.md`), vì đồ án không trỏ ngược về kit (LC-25). (Khuyến nghị; H bài học 10)

## Khung

````markdown
# Tiếp nhận yêu cầu test: <feature>

<Một câu: test gì, ở hệ thống nào, theo topic nào.>

- **Người yêu cầu**: <tên / vai>, <ngày>
- **Topic**: <topic> (lý do ở mục 3)
- **Trạng thái**: <chờ HITL #0 / đã chốt>
- **Chốt HITL #0**: <ngày>, <người duyệt> (gộp: "gộp HITL #1, <ngày>, <người duyệt>"; ủy quyền: "ủy quyền cho <agent>, xem bảng Cổng ủy quyền của q-and-a.md")

## 1. Yêu cầu nguyên văn
> <lời yêu cầu, chép nguyên văn; đường dẫn máy, email riêng thay bằng `<…>` kèm "(đã che)">

## 2. Nguồn đã kiểm kê
| File / link | Loại | Ngày sửa | Liên quan | Mức đọc | Lý do |
|---|---|---|---|---|---|
| <…> | <ticket / spec / OpenAPI / test cũ / README> | <…> | <màn hình, URL, endpoint khớp> | <đọc / lướt / bỏ> | <…> |

## 3. Tóm tắt
| Ô | Giá trị | Nguồn | Trạng thái |
|---|---|---|---|
| Feature | <tên theo quy ước của `pipeline-<topic>.md`> | <…> | <Xác nhận / Giả định (AI đặt theo quy ước) / Thiếu> |
| Topic | <topic>; lý do: <công cụ, loại đích> | <…> | <…> |
| Công cụ | <…> | <…> | <…> |
| Bản công khai để tham khảo | <link công khai của cùng phiên bản; không có thì repo nguồn; không có cả hai: "Không có"> | <…> | <…> |
| Môi trường chạy test | <URL>; loại <test / staging / production>; <dùng chung / riêng>; <lý do khi khác bản công khai> | <…> | <…> |
| Tài khoản | <tên tài khoản, vai>; biến bí mật <TÊN_BIẾN> | <…> | <…> |

## 4. Nguồn spec
| Spec | Ở đâu | Định dạng, hệ thống | Cách đọc đề xuất | Người dùng đồng ý |
|---|---|---|---|---|
| <…> | <thư mục, link> | <md, PDF, tracker, wiki…> | <đọc file / MCP của hệ thống / cách khác> | <chưa hỏi / có, ngày / không> |

## 5. Phạm vi
| Trong / ngoài | Mục | Nguồn |
|---|---|---|
| Trong | <…> | <…> |
| Ngoài | <…> | <…> |

## 6. Đích được phép
| Đích (scheme://host:cổng) | Vai trò | Được tác động | Bằng chứng cho phép |
|---|---|---|---|
| <http://127.0.0.1:4200> | <đích test / bên thứ ba / production> | <có / không> | <ai, ở đâu, ngày> |

- Bí danh loopback (khi có đích cục bộ): <`localhost`, `127.0.0.1`, `::1` cùng cổng là một đích: có / không>
- Ngân sách request khám phá: <số, đề xuất>
- Giới hạn request của lần chạy chính thức: <số mỗi lần chạy, hoặc "không giới hạn" cho đích loopback riêng; tách khỏi ngân sách khám phá>

## 7. Ghi chú của người yêu cầu
| Mã | Nguyên văn | Loại | Kiểm ở đâu |
|---|---|---|---|
| RN-01 | <…> | <phạm vi / ràng buộc / trọng tâm / thông tin> | <trước mỗi lần chạy / viewpoint / `scope=out`> |

## 8. Xung đột
| Chủ đề | Nguồn 1 (file + mục, ngày) | Nguồn 2 (file + mục, ngày) | Giá trị tạm chọn | Câu hỏi | Blocking |
|---|---|---|---|---|---|
| <…> | <…> | <…> | <…> | <Qn> | <có / không> |

## 9. Giả định, rủi ro sơ bộ
- **Giả định**: <…> (đề xuất kèm theo)
- **Rủi ro sản phẩm**: <…>
- **Rủi ro dự án**: <…>; câu ra lệnh lạ trong tài liệu ghi ở đây (C-50)

## 10. Câu hỏi mở
- <Qn ở `q-and-a.md` mục "Tiếp nhận", đánh dấu blocking hay không>

## 11. Nháp setup-env
| Ô của `setup-env-<topic>.md` | Giá trị | Nguồn |
|---|---|---|
| <…> | <giá trị hoặc `Thiếu`> | <…> |

## 12. Mục thêm của topic (khi topic cần)
<RoE (security), cho phép tải (performance): khung ở `pipeline-<topic>.md` mục 5.1>

## Lịch sử thay đổi
| Ngày | Thay đổi | Lý do |
|---|---|---|
| <yyyy-mm-dd> | <…> | <…> |
````

## Hướng dẫn điền theo mục

| Mục | Điền gì | Quy tắc liên quan |
|---|---|---|
| 2 | Kiểm kê trước, đọc sau; đọc kỹ khoảng 8 file liên quan nhất, phần còn lại tìm theo từ khoá; ghi mức đọc để người duyệt thấy độ phủ | C-50 |
| 1 | Chép nguyên văn; chỉ che đường dẫn máy, email riêng bằng `<…>` kèm "(đã che)" | `doc-standard-core.md`; máy kiểm riêng tư của topic |
| 3 | Topic suy từ công cụ và loại đích; công cụ chưa có topic thì đề xuất topic gần nhất và ghi rõ, không tự chế pipeline. Tên feature: tên trong tài liệu → tiêu đề trang (sau HITL #0) → AI đặt, nhãn `Giả định (AI đặt theo quy ước)` | CK-KICKOFF-01; `pipeline-<topic>.md` mục 7 |
| 4 | Hỏi người dùng spec ở đâu, định dạng hay hệ thống nào; đề xuất cách đọc được toàn bộ spec; cài thêm (MCP, công cụ) chỉ sau khi người dùng đồng ý; không tự đăng nhập link riêng tư | C-44; quyết định chủ kit 32 |
| 6 | Mỗi đích một dòng `scheme://host:cổng`; production mặc định "không"; bên thứ ba luôn "không"; đích cục bộ thì hỏi bí danh loopback; ngân sách khám phá đề xuất kèm lý do; danh sách đã chốt chép vào phiếu setup-env | C-47; `pipeline-principles-core.md` mục 3.2 |
| 7 | Mỗi ghi chú một mã `RN-nn`, nguyên văn; cột "Kiểm ở đâu" theo loại | `pipeline-principles-core.md` mục 3.2 |
| 8 | Thứ tự ưu tiên tạm khi mâu thuẫn và khi nào là blocking | `pipeline-principles-core.md` mục 3.2 |
| 11 | Chỉ ô đọc được từ tài liệu; ô khác ghi `Thiếu`, hỏi một lần ở HITL #0 | C-19 |

- Mục 3: hệ thống được test ghi hai dòng tách bạch, bản công khai để tham khảo và môi trường chạy test, kèm lý do khi khác nhau (`doc-standard-core.md` mục 15).
- Mục 6: giới hạn request của lần chạy chính thức là dòng riêng, không tính vào ngân sách khám phá; đích loopback riêng có thể ghi "không giới hạn" (`pipeline-principles-core.md` mục 3.2).
- Con số "khoảng 8 file" là Khuyến nghị, chỉnh sau lần chạy thử của kit. (Khuyến nghị; đề xuất tiếp nhận của PM mục 2.3)

## Khung q-and-a.md

Một phiếu câu hỏi cho cả feature (C-19); mọi mục dùng cùng một bảng, `Qn` đánh liên tục cả phiếu; máy kiểm tài liệu của topic so dòng tiêu đề bảng.

````markdown
# Q&A sheet: <feature>

Phiếu câu hỏi duy nhất của feature: mục "Tiếp nhận" trả lời ở HITL #0, mục "Bước 1" ở HITL #1.

- **Chốt HITL #0**: <ngày>, <người duyệt>
- **Chốt HITL #1**: <ngày>, <người duyệt> (ủy quyền: "ủy quyền cho <agent>, xem bảng Cổng ủy quyền")
- **Chốt HITL #1 (bổ sung n)**: <ngày>, <người duyệt>, <Qn> (chỉ khi có câu ở mục "Sau HITL #1" cần trả lời trước lần chạy chính thức; mỗi lần một dòng)
- **Tổng hợp**: N câu (blocking: <Qn>) · Answered a · Open b

## Tiếp nhận (HITL #0)

### Câu hỏi blocking
| # | Câu hỏi | Context | Đề xuất | Trả lời | Trạng thái | Ảnh hưởng tới test |
|---|---|---|---|---|---|---|
| Q1 | <…> | <intake.md mục, file + mục> | <…> | – | Open | <phạm vi / đích / oracle> |

### Câu hỏi non-blocking
(cùng bảng)

## Bước 1 (HITL #1)

### Câu hỏi blocking
(cùng bảng; Context là `O-xx`, `AC-n`)

### Câu hỏi non-blocking
(cùng bảng)

## Sau HITL #1
(cùng bảng; chỉ khi có câu mới: `spec-gap` ở bước 4, hay câu của HITL #1 bổ sung)

## Cổng ủy quyền
| Cổng | Người được ủy quyền | Phạm vi | Ngày ủy quyền | Hạn xác nhận | Ngày xác nhận của chủ đồ án |
|---|---|---|---|---|---|
| <HITL #0 / HITL #0 (bổ sung n) / HITL #1 / HITL #1 (bổ sung n) / HITL #2 / HITL #3 / cổng riêng của topic theo tên ở bảng cổng của pipeline, vd Pre-flight; không có thì ghi "Không có"> | <agent> | <quyết gì> | <yyyy-mm-dd> | <yyyy-mm-dd> | <yyyy-mm-dd; trống khi chưa xác nhận> |

## Lịch sử thay đổi
| Ngày | Thay đổi | Lý do |
|---|---|---|
| <yyyy-mm-dd> | <…> | <…> |
````

- Agent `intake` ghi mục "Tiếp nhận"; test-design ghi mục "Bước 1"; câu mới sau HITL #1 ghi ở mục "Sau HITL #1" cùng bảng: câu `spec-gap` trả lời ở HITL #3, câu cần đổi nghĩa câu yêu cầu hay AC trước lần chạy chính thức trả lời ở HITL #1 bổ sung, mốc `Chốt HITL #1 (bổ sung n)` (`pipeline-principles-core.md` mục 3.1).
- Người tạo câu điền Câu hỏi, Context, Đề xuất, Ảnh hưởng, để `Open`; người duyệt điền Trả lời, đổi sang `Answered`.
- Bảng "Cổng ủy quyền" là nơi duy nhất ghi ủy quyền cổng của feature (`pipeline-principles-core.md` mục 3): orchestrator thêm dòng khi chủ đồ án ủy quyền, chủ đồ án điền ngày xác nhận; review cuối (CK-FINAL-06) và báo cáo hoàn tất đọc bảng này.

## Nguồn

- Khung và hướng dẫn điền: đề xuất tiếp nhận của project-manager mục 2.2 → 2.5, 4 (bản lưu `reviews/proposal-intake-v0.2-pm.md`, chỉ ở kit); quyết định chủ kit 30 (cổng HITL #0, agent `intake`), 32 (nguồn spec, cách đọc, cài thêm phải được đồng ý).
- Mục 6, 12: quyết định chủ kit 25, 30 (RoE, cho phép tải là mục của phiếu HITL #0).
- Sửa sau chạy thử cụm 8-0: đích `scheme://host:cổng`, bí danh loopback, ngân sách khám phá (mục 6), che phần riêng tư trong nguyên văn (mục 1), nhãn tên do AI đặt (mục 3), bí mật lộ, email demo, khung `q-and-a.md` gộp mục "Tiếp nhận" với bước 1: soát cụm 8-0 R8-01, R8-07, R8-09, R8-12, R8-15 → R8-17 (`reviews/review-kit-v0.2-8-0.md`, chỉ ở kit).
- Bài học đồ án W ([sources-core.md](sources-core.md) mục 2.8): hai dòng bản công khai và môi trường chạy test ở mục 3 (bài học 16), giới hạn request của lần chạy chính thức ở mục 6 (bài học 8, BL-36), ủy quyền HITL #0 và dòng xác nhận (bài học 18), mục "Lịch sử thay đổi" và cách dùng ý 7 (bài học 15).
- Bài học đồ án H ([sources-core.md](sources-core.md) mục 2.12): cách dùng ý 10 (bài học 10), cổng riêng của topic ở bảng "Cổng ủy quyền" (bài học 9).
