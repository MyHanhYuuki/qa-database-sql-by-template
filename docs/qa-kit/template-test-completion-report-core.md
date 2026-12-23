# Khung báo cáo hoàn tất kiểm thử (template-test-completion-report-core)

Khung trống của báo cáo hoàn tất kiểm thử (test completion report) cho một đợt test hay cả đồ án.

- **Khung**: 9 mục: mục 1–8 của đồ án mẫu (đối chiếu ISTQB CTFL v4.0.1 mục 5.3.2), mục 9 từ nguồn S
- **Dùng khi**: kết thúc đợt test, sau RTM và review cuối (CK-CLOSE-05)
- **Người lập / soát**: orchestrator lập, qa-reviewer soát, người duyệt duyệt
- **Nguồn**: nguồn P: `docs/test-summary-report.md`; O ISTQB; S; ý của kit (K)

## Cách dùng

1. Copy khối "Khung" vào file báo cáo của đồ án ở cấp repo, một file mỗi đợt: `docs/test-completion-report-<đợt>.md` (`<đợt>` là ngày `yyyymmdd` hoặc tên đợt; đồ án mẫu: `docs/test-summary-report.md`). Review của qa-reviewer: `reviews/review-completion-<đợt>.md` ở gốc repo (soát PM v0.1 SP-11).
2. Ngôn ngữ theo quy ước của đồ án (C-30); đồ án mẫu viết tiếng Anh, khung ghi tên mục hai thứ tiếng.
3. Lấy mọi con số từ file sinh bằng script (RTM, kết quả lần chạy chính thức, `defects.md`, `test-cases.csv`), không đếm tay, không chép từ báo cáo khác (C-14).
4. Tỉ lệ có mẫu số bằng 0 ghi `N/A`; tỉ lệ đạt luôn đặt cạnh độ phủ (C-15, Khuyến nghị).
5. Test bug đã biết ghi Failed, không gộp vào Passed (C-13).
6. Người lập khác người soát: orchestrator lập thì qa-reviewer soát, không tự soát báo cáo của mình. (Khuyến nghị; K soát QA v0.1, AGT-01 bản sửa)
7. Viết theo giọng văn ở [doc-standard-core.md](doc-standard-core.md) mục 15: báo cáo nêu kết quả và căn cứ, không kể lại diễn biến các bước; sửa sau khi phát hành báo cáo ghi ở mục "Change history". (Khuyến nghị; W bài học 15)
8. Dòng nào của bảng "Cổng ủy quyền" ở `q-and-a.md` chưa có ngày xác nhận của chủ đồ án thì tiêu chí kết thúc nhóm 1 chưa đạt ([pipeline-principles-core.md](pipeline-principles-core.md) mục 3). (Khuyến nghị; W bài học 18)
9. Mục 9 "Cải tiến trong tương lai" ghi phần đồ án chưa làm, xếp theo rủi ro; mỗi dòng nêu điều kiện cần có trước khi làm để người đọc biết vì sao chưa làm. Mục 8 dòng "Đợt sau" trỏ các hạng mục của mục 9. (Khuyến nghị; S bài học 23)

## Khung

````markdown
# Test Completion Report (Báo cáo hoàn tất kiểm thử)

<Một câu: đã test gì (bao nhiêu feature, hệ thống nào), trong đợt nào.>

- **Prepared by (Người lập)**: <tên / vai> · <yyyy-mm-dd> · **Reviewed by (Người soát)**: <tên / vai>
- **Scope (Phạm vi)**: <hệ thống, số feature>
- **Results (Kết quả)**: <n TC · Passed a · known-bug fail b · c unexpected / d flaky>
- **Defects (Bug)**: <n reports, trạng thái (Critical · High · Medium · Low; P1 · P2 · P3)>
- **Source (Nguồn số liệu)**: <RTM, defects, test-cases, lần chạy chính thức; commit SHA của lần chạy làm căn cứ>

## Tóm tắt và khuyến nghị (Summary and recommendation)
<đặt lên đầu: kết luận phát hành / không phát hành; bug chưa sửa quan trọng nhất; rủi ro còn lại; phần chưa kiểm>

## 1. Phạm vi (Scope)
| Feature (id) | System | In scope | Official run |
|---|---|---|---|
| <…> | <…> | <…> | <tên lần chạy chính thức> |

**Out of scope (Ngoài phạm vi)**: <…>

**Planned, not done (Dự kiến, chưa làm)**: <…>

## 2. Môi trường (Environment)
- **Public reference build (Bản công khai để tham khảo)**: <link công khai của cùng phiên bản; không có thì repo nguồn; không có cả hai: "Không có">
- **Test environment (Môi trường chạy test)**: <nơi test chạy; lý do khi khác bản công khai>
- <trình duyệt / công cụ, phiên bản; hệ thống test dùng chung hay riêng>
- <CI: nền tảng, số worker, retry; PR chạy gì, nhánh chính chạy gì>

## 3. Kết quả (Results)
| Feature | TC | Passed | Known bug (expected fail) | Failed (unexpected) | Flaky | Blocked / Not run | AC covered | AC met | Test conditions in scope | Run time |
|---|---|---|---|---|---|---|---|---|---|---|
| <…> | | | | | | | <x/y> | <x/y> | | |
| **Total** | | | | | | | | | | |

<Ghi chú cách tính: "Known bug" = test bug đã biết fail đúng assertion của bug (đã đọc từng lỗi); Passed tách "pass lần đầu" với "pass sau retry" nếu có; độ phủ không trộn mẫu số.>

## 4. Bug theo severity và priority (Defects by severity and priority)
| Feature | Critical | High | Medium | Low | P1 | P2 | P3 | Reports |
|---|---|---|---|---|---|---|---|---|
| <…> | | | | | | | | |
| **Total** | | | | | | | | |

**Severity vs priority**: <cách chấm theo bảng tiêu chí duy nhất ở C-16 (bản của đồ án ở kế hoạch test mục 5.1); các lần chấm lại, ai quyết, ngày; số report khác cặp mặc định>

**Notable defects (Bug đáng chú ý)**
- <BUG-xx (severity): một câu hành vi sai>

## 5. Độ phủ (Coverage)
- **Requirements**: <x/y AC có ít nhất một TC; x/y AC met (mọi TC liên quan đạt)>
- **Techniques**: <kỹ thuật thiết kế đã dùng; phủ đủ tổ hợp ở đâu>
- **Independent reproduction**: <số bug đã tái hiện độc lập, cách làm>

## 6. Sai lệch và rủi ro (Deviations and risks)
| Item | Impact | Handling |
|---|---|---|
| <sai lệch so với kế hoạch: lịch, công sức, phạm vi> | <…> | <…> |
| <trở ngại khi test (môi trường, ngân sách, quyền)> | <…> | <…> |
| Exit criteria (test plan §7) | <nhóm 1 quy trình: đạt / không; nhóm 2 phát hành: đạt / không> | <…> |

**Exit criteria in detail (Đánh giá tiêu chí kết thúc)**
| Tiêu chí | Mục tiêu | Thực tế | Đạt |
|---|---|---|---|
| <100 % AC có TC> | <100 %> | <…> | <Đạt / Không> |
| <không còn Critical / High Open, trừ bug đã chấp nhận rủi ro> | <0> | <…> | <…> |
| <dòng của bảng "Cổng ủy quyền" ở `q-and-a.md` đã có ngày xác nhận của chủ đồ án> | <mọi dòng> | <…> | <…> |

**Unresolved risks and open defects (Rủi ro chưa xử lý, bug chưa sửa)**: <danh sách, quyết định, người chịu trách nhiệm>

## 7. Bài học (Lessons learned)
- <bài học, trỏ mục `docs/ai-log.md`>

## 8. Khuyến nghị (Recommendation)
- **System under test**: <phát hành / chưa; sửa gì trước (P1)>
- **Test suite**: <giữ test bug đã biết làm hồi quy; việc cải tiến bộ test còn lại>
- **Đợt sau**: <các hạng mục ở mục 9>

## 9. Cải tiến trong tương lai (Future improvements)
<phạm vi chưa phủ, xếp theo rủi ro; mỗi dòng có điều kiện trước khi làm>

| Hạng mục | Mục đích (rủi ro hay khoảng trống được phủ) | Điều kiện trước khi làm | Ước lượng |
|---|---|---|---|
| <feature, kỹ thuật hay môi trường chưa phủ> | <…> | <quyền, công cụ, môi trường, dữ liệu> | <S / M / L> |

## Phụ lục cho đội AI agent
- Commit SHA của lần chạy làm căn cứ: <sha7>
- Test dùng mock, test đang cách ly, TC chờ câu trả lời (nếu đồ án dùng các nhãn này): <danh sách>
- Testware dùng lại được và nơi lưu (CK-CLOSE-02): <…>
- Kết quả dọn dữ liệu, khôi phục môi trường (CK-CLOSE-03): <…>
- Link evidence: <…>

## Notes (Ghi chú)
- <dự án, thời điểm cập nhật, ngày chấm lại severity / priority>
- Numbers come from <RTM, defects, test-cases, lần chạy chính thức>.

## Change history (Lịch sử thay đổi)
| Date | Change | Reason |
|---|---|---|
| <yyyy-mm-dd> | <…> | <…> |
````

## Đối chiếu với ISTQB CTFL v4.0.1 mục 5.3.2

| Nội dung điển hình của báo cáo hoàn tất | Ở khung |
|---|---|
| Tóm tắt kiểm thử | "Tóm tắt và khuyến nghị", mục 1 |
| Đánh giá chất lượng sản phẩm và việc test theo mục tiêu và tiêu chí kết thúc của kế hoạch | mục 6 "Exit criteria in detail", mục 8 |
| Sai lệch so với kế hoạch (lịch, thời lượng, công sức) | mục 6 |
| Trở ngại khi test | mục 6 |
| Chỉ số test | mục 3, 4, 5 |
| Rủi ro chưa xử lý, bug chưa sửa | mục 6, "Tóm tắt và khuyến nghị" |
| Bài học liên quan tới việc test | mục 7 |

- Mục 9 "Cải tiến trong tương lai" thêm ngoài danh sách 5.3.2: cho người đọc thấy phạm vi chưa phủ và điều kiện để phủ (Khuyến nghị; S bài học 23).
- Ô "Mục tiêu / Thực tế / Đạt" cho từng tiêu chí kết thúc (Khuyến nghị; K).
- Đặt kết luận, bug chưa sửa, rủi ro còn lại và phần chưa kiểm lên đầu báo cáo, số liệu sau (Khuyến nghị; K).

## Ví dụ (đồ án mẫu)

- **Results**: 231 TC · Passed 142 · known-bug fail 89 · 0 unexpected / 0 flaky.
- **Defects**: 64 reports, all Open (5 Critical · 18 High · 21 Medium · 20 Low; 23 P1 · 23 P2 · 18 P3); 64 reports = 57 bug riêng + 7 biến thể ở feature sau.
- **Coverage**: 34/34 AC có ít nhất một TC; 7/34 met.
- **Exit criteria**: nhóm 1 (quy trình) đạt; nhóm 2 (phát hành) không đạt, còn 3 Critical + 16 High bug riêng Open, chưa có quyết định chấp nhận rủi ro.

## Nguồn

- Khung: nguồn P: `docs/test-summary-report.md` (commit `867d71c`), mục 1–8 theo nguồn P (giữ tên và thứ tự; mục 9 thêm theo nguồn S bài học 23), "Notes", nhãn mở đầu (Prepared by, Scope, Results, Defects, Source); số liệu của đồ án mẫu chuyển sang mục "Ví dụ (đồ án mẫu)".
- Thêm theo ISTQB CTFL v4.0.1 mục 5.3.2 (https://www.istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf, đã đọc trong đợt soát QA): bảng đánh giá tiêu chí kết thúc, sai lệch so với kế hoạch, trở ngại, rủi ro chưa xử lý; TPL-01.
- Thêm theo kết luận soát QA (AGT-01 bản sửa): người lập khác người soát, số liệu sinh bằng script; cột Blocked / Not run và tách pass lần đầu với flaky (TPL-01); phụ lục cho đội AI agent.
- Bài học đồ án W ([sources-core.md](sources-core.md) mục 2.8): hai dòng bản công khai và môi trường chạy test ở mục 2 (bài học 16); tiêu chí cổng ủy quyền đã xác nhận, cách dùng ý 8 (bài học 18); mục "Change history", cách dùng ý 7 (bài học 15). Dòng **Nguồn** của mở đầu ghi K thay cho mã nguồn đã gỡ.
- Bài học đồ án S ([sources-core.md](sources-core.md) mục 2.10): mục 9 "Cải tiến trong tương lai", dòng "Đợt sau" của mục 8, cách dùng ý 9 (bài học 23).
