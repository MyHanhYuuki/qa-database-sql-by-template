# Requirement của feature example

Yêu cầu mẫu cho bộ test mẫu của code mẫu: ràng buộc, đối soát, hàm và đồng thời trên Pagila và Chinook.

- **Feature**: `example` (test mẫu, xoá khi đồ án có feature thật)
- **Dữ liệu**: Pagila (DS-01), Chinook (DS-02) theo `db/snapshots.json`
- **Nguồn**: viết cho code mẫu, không phải requirement của một hệ thống thật

## Tiêu chí chấp nhận

- **AC-1**: Một lượt thuê (`rental`) chỉ trỏ tới bản đĩa (`inventory`) có thật; cùng ngày giờ, bản đĩa, khách không ghi hai lần.
- **AC-2**: Tổng của mỗi hoá đơn (`invoice.total`) bằng tổng `unit_price × quantity` của các dòng của nó.
- **AC-3**: `film_in_stock(phim, cửa hàng)` trả các bản đĩa của phim ở cửa hàng đó không có lượt thuê đang mở.
- **AC-4**: Hai lần tăng giá thuê đồng thời không làm mất lần nào; người ghi phải chờ khoá thì bỏ cuộc sau `lock_timeout`.
