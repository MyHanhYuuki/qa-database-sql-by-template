# RTM của feature pagila-rental-payment

Ma trận truy vết AC → TC → kết quả lần chạy chính thức hợp lệ, sinh bằng `scripts/build_rtm.py`; không sửa tay.

- **Lần chạy đọc được**: 1, hợp lệ chính thức 1
- **AC**: 11; TC 25
- **Luật**: mọi test của TC trong mọi lần chạy chính thức hợp lệ của code hiện tại, xấu nhất thắng; bất biến theo cột invariant của CSV, cần đối chứng âm đỏ của fixture neg

## Theo AC

| AC | TC | Kết quả TC | Kết luận AC |
|---|---|---|---|
| AC-1 | TC-001, TC-002 | Passed, Passed | Đạt |
| AC-2 | TC-003, TC-004 | Passed, Passed | Đạt |
| AC-3 | TC-005, TC-006, TC-007, TC-008, TC-009 | Failed, Failed, Failed, Passed, Passed | Không đạt |
| AC-4 | TC-010, TC-011 | Passed, Passed | Đạt |
| AC-5 | TC-012, TC-013 | Passed, Failed | Không đạt |
| AC-6 | TC-014, TC-019 | Failed, Passed | Không đạt |
| AC-7 | TC-015, TC-016 | Failed, Passed | Không đạt |
| AC-8 | TC-017, TC-018 | Failed, Failed | Không đạt |
| AC-9 | TC-020 | Passed | Đạt |
| AC-10 | TC-021 | Passed | Đạt |
| AC-11 | TC-022, TC-023, TC-024, TC-025 | Passed, Passed, Passed, Passed | Đạt |

## Chi tiết

| TC | Tiêu đề | Đối tượng | Lớp dữ liệu | Bất biến | Kết quả | Test đạt | x/N | Lần chạy | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|
| TC-001 | film_in_stock khớp truy vấn độc lập trên các phân vùng phim, cửa hàng | public.film_in_stock | snapshot |  | Passed | 2/2 | – | run-20261223T114604Z | – |
| TC-002 | Bản đĩa mới có sẵn, rời tập khi thuê, quay lại khi trả | public.film_in_stock | transaction |  | Passed | 1/1 | – | run-20261223T114604Z | – |
| TC-003 | inventory_held_by_customer khớp lượt thuê mở trên mọi bản đĩa có một lượt mở | public.inventory_held_by_customer | snapshot |  | Passed | 1/1 | – | run-20261223T114604Z | – |
| TC-004 | inventory_held_by_customer theo vòng đời lượt thuê | public.inventory_held_by_customer | transaction |  | Passed | 1/1 | – | run-20261223T114604Z | – |
| TC-005 | Lượt thuê mở thứ hai trên cùng bản đĩa bị từ chối | public.rental | transaction |  | Failed | 0/1 | – | run-20261223T114604Z | – |
| TC-006 | Không có lượt thuê chồng thời gian trên cùng bản đĩa (INV-01) | public.rental | transaction | INV-01 | Failed | 0/1 | – | run-20261223T114604Z | – |
| TC-007 | Hai phiên kiểm rồi thuê cùng bản đĩa ở READ COMMITTED: đúng một lượt mở | public.rental | disposable |  | Failed | 0/1 | 0/20 READ COMMITTED: đúng một lượt thuê mở khi hai phiên kiểm rồi thuê | run-20261223T114604Z | – |
| TC-008 | Hai phiên kiểm rồi thuê ở SERIALIZABLE: một commit, một lỗi 40001 | public.rental | disposable |  | Passed | 1/1 | 20/20 SERIALIZABLE: phiên sau bị từ chối, đúng một lượt thuê mở | run-20261223T114604Z | – |
| TC-009 | Hai phiên cùng trả một lượt thuê: đúng một phiên ghi | public.rental | disposable |  | Passed | 1/1 | 20/20 hai phiên trả cùng lượt thuê: đúng một phiên ghi | run-20261223T114604Z | – |
| TC-010 | Trigger last_updated trên rental theo bảng quyết định | public.rental;public.last_updated | transaction |  | Passed | 1/1 | – | run-20261223T114604Z | – |
| TC-011 | Trigger last_updated trên inventory | public.inventory;public.last_updated | transaction |  | Passed | 1/1 | – | run-20261223T114604Z | – |
| TC-012 | Thanh toán vào đúng phân vùng tháng UTC | public.payment | transaction |  | Passed | 1/1 | – | run-20261223T114604Z | – |
| TC-013 | Biên ngày thanh toán theo phân vùng | public.payment | transaction |  | Failed | 0/1 | – | run-20261223T114604Z | – |
| TC-014 | Biên số tiền và làm tròn | public.payment | transaction |  | Failed | 0/1 | – | run-20261223T114604Z | – |
| TC-015 | Thanh toán mồ côi bị từ chối ở mọi phân vùng | public.payment | transaction |  | Failed | 0/1 | – | run-20261223T114604Z | – |
| TC-016 | Không có thanh toán mồ côi trên dữ liệu (INV-02) | public.payment | transaction | INV-02 | Passed | 1/1 | – | run-20261223T114604Z | – |
| TC-017 | Khách của thanh toán là khách của lượt thuê (INV-03) | public.payment;public.rental | transaction | INV-03 | Failed | 0/1 | – | run-20261223T114604Z | – |
| TC-018 | Thanh toán không sớm hơn ngày thuê (INV-04) | public.payment;public.rental | transaction | INV-04 | Failed | 0/1 | – | run-20261223T114604Z | – |
| TC-019 | Không có thanh toán âm trên dữ liệu (INV-05) | public.payment | transaction | INV-05 | Passed | 1/1 | – | run-20261223T114604Z | – |
| TC-020 | Thuê rồi trả tiền trong một giao dịch, bước trả tiền lỗi: không lưu gì | public.rental;public.payment | transaction |  | Passed | 1/1 | – | run-20261223T114604Z | – |
| TC-021 | Vai ứng dụng không TRUNCATE, không ALTER bảng thuê, thanh toán | public.rental;public.payment | transaction |  | Passed | 4/4 | – | run-20261223T114604Z | – |
| TC-022 | Migration 001, 002 lên, xuống, lên lại theo từng pha | db/migrations;public.rental | disposable |  | Passed | 1/1 | – | run-20261223T114604Z | – |
| TC-023 | Code ghi cũ ở pha mở rộng và pha thu hẹp | db/migrations;public.rental | disposable |  | Passed | 1/1 | – | run-20261223T114604Z | – |
| TC-024 | Hạn trả của mọi lượt thuê sau backfill (INV-06) | db/migrations;public.rental | disposable | INV-06 | Passed | 1/1 | – | run-20261223T114604Z | – |
| TC-025 | Migration bị chặn khoá dừng sau lock_timeout, không để lại thay đổi | db/migrations;public.rental | disposable |  | Passed | 1/1 | – | run-20261223T114604Z | – |
