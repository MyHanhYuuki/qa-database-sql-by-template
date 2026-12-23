# Q&A sheet: pagila-rental-payment

Phiếu câu hỏi duy nhất của feature: mục "Tiếp nhận" trả lời ở HITL #0, mục "Bước 1" ở HITL #1, mục "Sau HITL #1" khi phát sinh.

- **Chốt HITL #0**: 2026-12-23, orchestrator (chủ đồ án giao; PM+QA xác nhận sau)
- **Chốt HITL #1**: 2026-12-23, orchestrator (chủ đồ án giao; PM+QA xác nhận sau)
- **Tổng hợp**: 23 câu (blocking: Q1 → Q3, Q8, Q10 → Q12, Q17, Q19, Q22, Q23) · Answered 23 · Open 0

Pagila không có đặc tả nghiệp vụ. Cột "Trả lời" là quyết định của vai PM (orchestrator theo ủy quyền); mỗi câu trả lời là giả định của đồ án, không phải hành vi được tác giả Pagila công bố. Số đếm ở cột "Context" là quan sát `O-xx` trên bản chụp DS-01 (`spec-review.md` mục 3), không phải oracle.

## Tiếp nhận (HITL #0)

Không có câu blocking: đích, bản chụp, vai và người duyệt test phá huỷ đã có trong lời giao việc (`intake.md` mục 1, 6, 12).

## Bước 1 (HITL #1)

### Câu hỏi blocking
| # | Câu hỏi | Context | Đề xuất | Trả lời | Trạng thái | Ảnh hưởng tới test |
|---|---|---|---|---|---|---|
| Q1 | Một bản đĩa có được ở tay hai khách cùng lúc không? Khoảng thuê của cùng bản đĩa có được chồng nhau không? CSDL có phải chặn lượt thuê mở thứ hai không? | O-01: 2 908 cặp lượt thuê chồng thời gian trên cùng bản đĩa; O-02: 3 bản đĩa có 2 lượt thuê mở; không có ràng buộc nào trên `rental` ngăn việc này | Không được chồng; khoảng nửa mở `[rental_date, return_date)`, trả và thuê lại cùng thời điểm là hợp lệ; CSDL phải chặn lượt thuê mở thứ hai (tồn kho là rủi ro cao) | Đồng ý đề xuất. Dữ liệu mẫu vi phạm là `data-issue` của bản chụp, không sửa bản chụp. Sau đợt (2026-12-23, PM + QA thay chủ đồ án): xác nhận: O-02 và TC-007 (0/20 ở READ COMMITTED) cho thấy chỉ CSDL chặn được chắc chắn | Answered | AC-3, INV-01, TC-005 → TC-008 |
| Q2 | Thanh toán có được ghi sớm hơn ngày thuê của lượt thuê không (trả trước)? CSDL có phải chặn không? | O-03: 14 665 thanh toán sớm hơn ngày thuê, lệch từ 6 phút tới 211 ngày | Không được; lượt thuê phải có trước khi thanh toán cho nó; kiểm bằng đối soát, không bắt CSDL chặn (kiểm chéo bảng phân vùng tốn kém, ứng dụng kiểm) | Đồng ý đề xuất | Answered | AC-8, INV-04, TC-018 |
| Q3 | Khách của thanh toán có phải là khách của lượt thuê không? | O-04: 5 thanh toán, cùng lượt thuê 4591 (lượt có 6 thanh toán), ghi cho 5 khách khác khách thuê | Phải bằng; kiểm bằng đối soát, CSDL không bắt buộc chặn | Đồng ý đề xuất | Answered | AC-8, INV-03, TC-017 |
| Q8 | Số tiền thanh toán: 0 có hợp lệ không, số âm thì sao, giới hạn trên? | O-12: 24 thanh toán 0,00; kiểu `numeric(5,2)`; không có `CHECK` | 0 hợp lệ (khuyến mãi); số âm không hợp lệ (hoàn tiền không thuộc luồng này), CSDL phải từ chối; trên cùng 999,99 theo kiểu | Đồng ý đề xuất. Sau đợt (2026-12-23, PM + QA thay chủ đồ án): xác nhận; trần 999,99 lấy từ kiểu là oracle yếu, đã ghi (kế hoạch mục 2.1) | Answered | AC-6, INV-05, TC-014, TC-019 |
| Q10 | Múi giờ của nghiệp vụ, của ranh giới tháng? | `TimeZone` của máy chủ UTC; phân vùng chia theo nửa đêm UTC | UTC cho lưu trữ và ranh giới tháng | Đồng ý đề xuất | Answered | AC-5, TC-012, TC-013 |
| Q11 | Thanh toán phải ghi được cho khoảng ngày nào? Trước ngày mở cửa hàng thì sao? | O-09: phân vùng `payment` phủ 2022-01-01 → 2026-08-01 (UTC); ngày hiện tại 2026-12-23 ngoài phân vùng; không có phân vùng mặc định | Từ ngày mở 2022-01-01 00:00 UTC tới ngày hiện tại, không có hạn trên cố định; trước ngày mở: từ chối | Đồng ý đề xuất. Sau đợt (2026-12-23, PM + QA thay chủ đồ án): xác nhận; ca `now()` của TC-013 phụ thuộc ngày chạy, đã ghi ở báo cáo | Answered | AC-5, TC-012, TC-013 |
| Q12 | CSDL có phải bảo đảm thanh toán tham chiếu lượt thuê, khách, nhân viên có thật ở mọi phân vùng không? | O-10: chỉ 6/55 phân vùng (2022-01 → 2022-06) có khoá ngoại; bảng cha không có; dữ liệu hiện có 0 thanh toán mồ côi | Có: mọi phân vùng, cả bảng cha; thanh toán mồ côi là sai tiền | Đồng ý đề xuất. Sau đợt (2026-12-23, PM + QA thay chủ đồ án): xác nhận (dữ liệu hiện có 0 mồ côi, quy tắc không mâu thuẫn bản chụp) | Answered | AC-7, INV-02, TC-015, TC-016 |
| Q17 | Hai phiên cùng thuê một bản đĩa đang sẵn, hay cùng ghi trả một lượt thuê: mong đợi gì, chạy bao nhiêu lần? | DB-06; thăm dò của kit: mất cập nhật 20/20 ở READ COMMITTED | Thuê: đúng một phiên được lượt thuê mở, phiên kia nhận lỗi (`23505`, `23P01` hay `40001` đều chấp nhận, ứng dụng báo người dùng); trả: đúng một phiên ghi được 1 dòng, phiên kia 0 dòng; N = 20 mỗi kịch bản, định trước | Đồng ý đề xuất | Answered | AC-3, TC-007 → TC-009 |
| Q19 | Migration hạn trả: công thức, hai pha, luật `last_update`, ai duyệt test phá huỷ? | AC-11; DB-07; trigger `last_updated` đổi `last_update` khi backfill bằng `UPDATE` | `due_date` = `rental_date` + `rental_duration` ngày (UTC); pha mở rộng giữ code ghi cũ chạy nhờ trigger điền hạn trả; pha thu hẹp bắt buộc cột, gỡ trigger; sau xuống, mọi cột trừ `last_update` như trước, `last_update` đổi ở mọi dòng là ngoại lệ đã biết; test phá huỷ (migration, `DROP DATABASE` của bản sao) do orchestrator duyệt theo ủy quyền, chỉ trên CSDL dùng một lần | Đồng ý đề xuất. Sau đợt (2026-12-23, PM + QA thay chủ đồ án): xác nhận, gồm người duyệt test phá huỷ; "UTC" dựa vào `TimeZone` UTC của máy chủ, ghim trong migration là việc đợt sau (báo cáo mục 9) | Answered | AC-11, INV-06, TC-022 → TC-025 |

| Q22 | Hai lượt thuê đã trả mà chồng thời gian trên cùng bản đĩa có sai không? CSDL có phải chặn không? | Review D-02: trong 2 908 cặp của O-01 có cặp gồm hai lượt đã trả; AC-3 cũ chỉ nói chặn lượt mở thứ hai | Sai dữ liệu (một bản đĩa không thể ở tay hai khách); kiểm bằng đối soát INV-01; CSDL chỉ bắt buộc chặn lượt mở thứ hai (chặn chồng của lượt đã trả cần ràng buộc loại trừ trên khoảng thời gian, để ngoài phạm vi) | Đồng ý đề xuất. Sau đợt (2026-12-23, PM + QA thay chủ đồ án): xác nhận | Answered | AC-3 (a), (b); INV-01, TC-005, TC-006 |
| Q23 | Biên trên của ngày thanh toán theo requirement: ngày tương lai thì sao? Ai tạo phân vùng tháng mới, khi nào? | Review D-03: biên 2026-07 / 2026-08 lấy từ định nghĩa phân vùng | Ngày tương lai ngoài phạm vi (ứng dụng chặn); phân vùng của tháng mới phải có trước khi tháng bắt đầu, việc vận hành của CSDL; biên 2026-07-31 / 2026-08-01 là biên cấu trúc dùng làm giá trị đầu vào, kỳ vọng vẫn từ AC-5 | Đồng ý đề xuất | Answered | AC-5, TC-013 |

### Câu hỏi non-blocking
| # | Câu hỏi | Context | Đề xuất | Trả lời | Trạng thái | Ảnh hưởng tới test |
|---|---|---|---|---|---|---|
| Q4 | `customer.active` và `activebool` lệch nhau: cột nào là chuẩn? | O-05: 43 khách lệch | `activebool` là chuẩn, `active` là cột cũ; bảng `customer` ngoài phạm vi feature | Đồng ý đề xuất; ghi "Cải tiến trong tương lai" | Answered | Không có TC |
| Q5 | Nhân viên có phải cùng cửa hàng với bản đĩa được thuê không? | O-06: 51 805 / 51 805 lượt thuê có nhân viên khác cửa hàng của bản đĩa | Không có yêu cầu: giả định nhân viên làm cho cả chuỗi | Đồng ý đề xuất | Answered | Không có bất biến |
| Q6 | Khách đang không hoạt động có lượt thuê: có sai không? | O-07: 222 lượt thuê của khách `activebool` = false | Không sai: trạng thái là hiện tại, không phải lúc thuê | Đồng ý đề xuất | Answered | Không có bất biến |
| Q7 | Mỗi lượt thuê phải có đúng một thanh toán không? | O-08: 749 lượt thuê chưa có thanh toán; lượt 4591 có 6 thanh toán | Không: trả sau và trả nhiều lần đều được; chỉ quy tắc của Q2, Q3 | Đồng ý đề xuất | Answered | Không có bất biến |
| Q9 | Làm tròn số tiền? | Kiểu `numeric(5,2)` làm tròn nửa xa số 0 | Chấp nhận cách làm tròn của kiểu (1,005 → 1,01) | Đồng ý đề xuất | Answered | AC-6, TC-014 |
| Q13 | `film_in_stock` trả gì: mã bản đĩa hay số lượng? Tham số NULL? | Tham số ra tên `p_film_count` nhưng hàm trả tập `inventory_id` | Trả tập mã bản đĩa; số lượng là số dòng; tham số NULL trả tập rỗng | Đồng ý đề xuất | Answered | AC-1, TC-001, TC-002 |
| Q14 | `inventory_held_by_customer` khi bản đĩa có hai lượt thuê mở? | O-02; hàm `SELECT … INTO` không `STRICT` lấy một dòng bất kỳ | Không định nghĩa vì AC-3 cấm trạng thái này; test chỉ kiểm bản đĩa có tối đa một lượt mở; ba bản đĩa vi phạm thuộc INV-01 | Đồng ý đề xuất | Answered | AC-2, TC-003, TC-004 |
| Q15 | Trigger `last_updated`: `UPDATE` tự ghi `last_update` khác hay không đổi gì thì sao; `INSERT` truyền `last_update` thì sao? | Trigger chỉ `BEFORE UPDATE` | `UPDATE` nào cũng đặt thời điểm giao dịch; `INSERT` giữ giá trị truyền vào (nhập dữ liệu cũ), không truyền thì mặc định `now()` | Đồng ý đề xuất | Answered | AC-4, TC-010, TC-011 |
| Q16 | Thuê và trả tiền trong một giao dịch, bước thanh toán lỗi: lượt thuê có được giữ không? | DB-05 | Không: cả giao dịch không lưu gì | Đồng ý đề xuất | Answered | AC-9, TC-020 |
| Q18 | Vai ứng dụng được làm gì trên bảng thuê, thanh toán? | Vai test `qa_test`: `SELECT/INSERT/UPDATE/DELETE`, không `TRUNCATE` | Không `TRUNCATE`, không `ALTER`; kiểm hai việc này | Đồng ý đề xuất | Answered | AC-10, TC-021 |
| Q20 | `rental.last_update` sớm hơn `rental_date`: có sai không? Lượt thuê mở quá hạn thì sao? | O-11: 15 862 lượt thuê có `last_update` < `rental_date`; O-13: 241 lượt mở, đều quá 30 ngày | Không có quan hệ bắt buộc giữa giờ hệ thống và ngày nghiệp vụ; quá hạn thuộc phí trễ hạn, ngoài phạm vi | Đồng ý đề xuất | Answered | Không có bất biến |
| Q21 | Duyệt kế hoạch test `docs/ke-hoach-kiem-thu.md` sau review PM (`reviews/pm/20261223-kickoff.md`)? | CK-KICKOFF-17 | Duyệt bản sau lượt sửa | Duyệt; kế hoạch do orchestrator viết và duyệt theo ủy quyền, PM + QA xác nhận sau đợt | Answered | Phạm vi, tiêu chí |

## Cổng ủy quyền
| Cổng | Người được ủy quyền | Phạm vi | Ngày ủy quyền | Hạn xác nhận | Ngày xác nhận của chủ đồ án |
|---|---|---|---|---|---|
| HITL #0 | orchestrator (agent AI) | Đích `postgresql://127.0.0.1:55432`, bản chụp DS-01, vai `postgres` / `qa_test`, người duyệt test phá huỷ | 2026-12-23 | 2026-12-30 | 2026-12-23 (chủ đồ án giao PM, QA xác nhận) |
| HITL #1 | orchestrator (agent AI) | Trả lời Q1 → Q23 với vai PM; duyệt requirement AC-1 → AC-11, bất biến INV-01 → INV-06, kế hoạch test; sau review intake, test-design và lượt sửa | 2026-12-23 | 2026-12-30 | 2026-12-23 (chủ đồ án giao PM, QA xác nhận) |
| HITL #2 | orchestrator (agent AI) | Duyệt `test-cases.csv` TC-001 → TC-025, `data-plan.md` (ba lớp, N = 20, test phá huỷ) sau review test-impl và lượt sửa | 2026-12-23 | 2026-12-30 | 2026-12-23 (chủ đồ án giao PM, QA xác nhận) |
| HITL #3 | orchestrator (agent AI) | Duyệt 4 `real-bug` (BUG-01 → BUG-04) và 3 `data-issue` (BUG-05 → BUG-07), severity, priority, `Deferred`, không sửa bản chụp (`triage.md` mục 3) | 2026-12-23 | 2026-12-30 | 2026-12-23 (chủ đồ án giao PM, QA xác nhận) |

Giới hạn đã biết (review D-11, M-13): người trả lời, người duyệt test phá huỷ và tác giả của đề xuất là cùng một vai (orchestrator); các câu ảnh hưởng nhiều nhất tới kết luận (Q1, Q8, Q11, Q12, Q19, Q22) được nêu riêng để xác nhận sau đợt; project-manager và qa-reviewer, theo giao việc của chủ đồ án, đã xác nhận cả sáu câu (mục "Căn cứ xác nhận").

Xác nhận của project-manager (`reviews/pm/20261223-closing.md`, 2026-12-23): HITL #0 xác nhận; HITL #1 xác nhận có điều kiện (sáu câu Q1, Q8, Q11, Q12, Q19, Q22), điều kiện đã đạt khi sáu câu được xác nhận; HITL #2 xác nhận; HITL #3 xác nhận có điều kiện, điều kiện (BUG-04 P1, BUG-06 Critical) đã làm. qa-reviewer soát mọi bước (`reviews/`).

Chủ đồ án giao các cổng HITL #0 → #3 của đợt này cho orchestrator; mỗi cổng thêm một dòng khi quyết định. Project-manager và qa-reviewer xem lại; ngày xác nhận điền sau đợt. Nhãn cổng ghi dạng `YYYY-MM-DD, <người duyệt>` vì `run_tests.py --official` chỉ nhận dạng đó (DB-20). Pipeline database-sql không có cổng pre-flight riêng: điều kiện trước lần chạy chính thức là ba nhãn `Chốt HITL #0` → `#2` và file quyết định lần chạy đã commit, do `run_tests.py --official` kiểm.

### Căn cứ xác nhận (2026-12-23)
Chủ đồ án giao project-manager và qa-reviewer xem lại bốn dòng trên thay mình: project-manager quyết, qa-reviewer kiểm quyết định khớp AC, INV, TC, bug và báo cáo. Hai vai cùng xác nhận cả bốn cổng và sáu câu Q1, Q8, Q11, Q12, Q19, Q22; không đổi câu trả lời nào, nên không đổi AC, INV, TC, bug, RTM và không cần lần chạy chính thức mới.

| Cổng | Căn cứ |
|---|---|
| HITL #0 | Đích là CSDL cục bộ `127.0.0.1:55432` của đồ án, ảnh ghim digest, bản chụp DS-01 ghim SHA-256; vai `qa_test` không superuser; test phá huỷ chỉ trên CSDL dùng một lần, mọi lần chạy xoá CSDL của mình (`leftover_disposable` rỗng); không đụng hệ thống ngoài đồ án |
| HITL #1 | 23/23 câu có trả lời và ảnh hưởng tới test; sáu câu then chốt xác nhận theo bằng chứng: Q1, Q22 (O-01, O-02; TC-007 0/20 ở READ COMMITTED, TC-008 20/20 ở SERIALIZABLE), Q8 (O-12: 24 thanh toán 0,00, không có số âm), Q11 (O-09: phân vùng dừng ở 2026-08-01, trước ngày hiện tại), Q12 (O-10: 6/55 phân vùng có khoá ngoại, 0 thanh toán mồ côi), Q19 (công thức khớp migration `001`, TC-022 → TC-025 đạt, INV-06 có đối chứng âm đỏ); AC-1 → AC-11, INV-01 → INV-06 không đổi sau nhãn |
| HITL #2 | 25 TC phủ 11/11 AC và 27/30 viewpoint (3 ngoài phạm vi có lý do); ba lớp dữ liệu, N = 20 định trước; lần chính thức hợp lệ, 6/6 đối chứng âm đỏ; `test-cases.csv`, `data-plan.md` không đổi sau lần chính thức |
| HITL #3 | 4 `real-bug`, 3 `data-issue` đúng bằng chứng của lần chính thức và `repro.sql` chạy 2/2 lần; BUG-04 P1, BUG-06 Critical theo PM-C-02; `Deferred`, không sửa bản chụp, không đổi kỳ vọng, không chạy lại lần chính thức |

Hạng mục sau (không làm ở đợt này vì đổi `code_hash`): ghim `TimeZone` UTC trong migration `001` để "(UTC)" của Q19 không dựa vào cấu hình máy chủ (báo cáo mục 9).

## Lịch sử thay đổi
| Ngày | Thay đổi | Lý do |
|---|---|---|
| 2026-12-23 | Tạo phiếu; Q1 → Q21 và câu trả lời của vai PM | Bước 1 |
| 2026-12-23 | Thêm Q22, Q23; ghi giới hạn của cổng ủy quyền; nhãn `Chốt HITL #0`, `#1` ghi sau review và lượt sửa | Review intake I-01, test-design D-01 → D-03, D-11 |
| 2026-12-23 | Điền ngày xác nhận cho bốn dòng của bảng Cổng ủy quyền, thêm mục "Căn cứ xác nhận"; ghi xác nhận sau đợt ở Q1, Q8, Q11, Q12, Q19, Q22 | Chủ đồ án giao project-manager, qa-reviewer xác nhận |
