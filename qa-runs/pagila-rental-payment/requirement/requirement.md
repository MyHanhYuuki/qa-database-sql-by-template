# Requirement: pagila-rental-payment

Ticket mô phỏng cho luồng thuê và thanh toán của cửa hàng cho thuê đĩa trên bộ dữ liệu Pagila, viết thành tiêu chí chấp nhận kiểm được.

- **Nguồn**: lời giao việc ở `intake.md` mục 1; câu trả lời của vai PM ở `q-and-a.md` (Q1 → Q23)
- **Hệ thống**: Pagila (DS-01) nạp vào PostgreSQL 18.7 cục bộ (`docs/he-thong-duoc-test.md`)
- **Trạng thái**: chốt ở HITL #1 (2026-12-23)

## 1. Bối cảnh

Pagila là bản chuyển sang PostgreSQL của bộ dữ liệu mẫu Sakila. Pagila không có đặc tả nghiệp vụ chính thức. Ticket này là bản mô phỏng của đồ án: vai PM đặt quy tắc nghiệp vụ, ghi giả định ở `q-and-a.md`. Mọi "bug" của đồ án là lệch so với ticket này.

Quy tắc đặt sau lần khám phá dữ liệu (O-01 → O-13); AC-5 (ngày mở) và AC-6 (999,99) có biên lấy từ schema, là oracle yếu hơn (kế hoạch mục 2.1).

Luồng: khách thuê một bản đĩa (`inventory`) ở cửa hàng → hệ thống ghi lượt thuê (`rental`) → khách trả đĩa (`return_date`) → thanh toán (`payment`) ghi cho lượt thuê.

## 2. Tiêu chí chấp nhận

- **AC-1**: `film_in_stock(phim, cửa hàng)` trả đúng tập mã bản đĩa (`inventory_id`) của phim đó ở cửa hàng đó mà không có lượt thuê mở (`return_date` rỗng); bản đĩa chưa từng được thuê là có sẵn; phim không có bản đĩa ở cửa hàng trả tập rỗng (Q13).
- **AC-2**: `inventory_held_by_customer(bản đĩa)` trả mã khách của lượt thuê đang mở trên bản đĩa đó; không có lượt thuê mở thì trả NULL (Q14).
- **AC-3**: Tại một thời điểm một bản đĩa ở tay tối đa một khách. (a) Dữ liệu: khoảng thuê `[rental_date, return_date)` của cùng bản đĩa không chồng nhau, kể cả lượt đã trả; lượt chưa trả kéo dài vô hạn; trả và thuê lại cùng thời điểm là hợp lệ; kiểm bằng đối soát (Q1, Q22). (b) CSDL: từ chối lượt thuê mở thứ hai trên cùng bản đĩa, kể cả khi hai phiên ghi đồng thời; CSDL không bắt buộc chặn chồng nhau của lượt đã trả (Q22). (c) Hai phiên cùng ghi trả một lượt thuê thì đúng một phiên ghi được (Q17).
- **AC-4**: Mọi lệnh `UPDATE` trên `rental`, `inventory` đặt `last_update` bằng thời điểm của giao dịch, kể cả khi lệnh tự ghi giá trị khác hay không đổi cột nào; `INSERT` giữ giá trị `last_update` được truyền vào, không truyền thì lấy thời điểm hiện tại (Q15).
- **AC-5**: Thanh toán ghi được cho mọi ngày từ ngày cửa hàng mở (2022-01-01 00:00 UTC) tới ngày hiện tại, vào đúng phân vùng của tháng (UTC); trước ngày mở thì bị từ chối; phân vùng của tháng mới phải có trước khi tháng bắt đầu (Q10, Q11, Q23).
- **AC-6**: Số tiền thanh toán không âm, tối đa 999,99, hai chữ số thập phân, làm tròn nửa xa số 0; CSDL từ chối số âm và số vượt (Q8, Q9).
- **AC-7**: Mỗi thanh toán tham chiếu lượt thuê, khách, nhân viên có thật, ở mọi phân vùng; CSDL từ chối thanh toán mồ côi (Q12).
- **AC-8**: Thanh toán thuộc đúng khách của lượt thuê và không sớm hơn ngày thuê; quy tắc kiểm trên dữ liệu (đối soát), CSDL không bắt buộc chặn (Q2, Q3).
- **AC-9**: Thuê và trả tiền trong một giao dịch: một bước lỗi thì không bước nào được lưu (Q16).
- **AC-10**: Vai ứng dụng (vai test) không xoá cắt (`TRUNCATE`), không đổi cấu trúc bảng thuê, thanh toán (Q18).
- **AC-11**: Migration thêm hạn trả `rental.due_date` theo hai pha. Pha mở rộng: thêm cột cho phép rỗng, điền mọi lượt thuê cũ bằng `rental_date` + `film.rental_duration` ngày, code ghi cũ (không biết cột) vẫn chạy và được điền hạn trả. Pha thu hẹp: cột bắt buộc, gỡ phần tương thích cho code ghi cũ. Mỗi pha lên, xuống, lên lại được; xuống trả dữ liệu như trước theo luật `last_update` ở `data-plan.md`; migration bị chặn khoá thì dừng sau `lock_timeout` và không để lại thay đổi (Q19).

- AC-3 (c) và AC-9 không có function của Pagila đứng sau: luồng thuê, trả là câu lệnh của ứng dụng. TC-009, TC-020 kiểm cách dùng giao dịch và khoá mà luồng dựa vào; chúng chỉ đỏ khi engine đổi hành vi, ghi rõ ở báo cáo (review D-04).

## 3. Ngoài phạm vi

- Phí trễ hạn, số dư khách (`get_customer_balance`), báo cáo thưởng (`rewards_report`).
- Trạng thái khách (`active`, `activebool`), cửa hàng của nhân viên (Q4, Q5, Q6).
- Hiệu năng truy vấn, sao lưu, phần vector.

## Lịch sử thay đổi

| Ngày | Thay đổi | Lý do |
|---|---|---|
| 2026-12-23 | Tạo ticket mô phỏng AC-1 → AC-11 | Bước 1, HITL #1 |
| 2026-12-23 | AC-3 tách (a), (b), (c) theo Q22; AC-5 thêm Q23; ghi giới hạn của AC-3 (c), AC-9 | Review test-design D-02 → D-04 |
