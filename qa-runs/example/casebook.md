# Sổ truy vấn đối soát: example

Bất biến của feature mẫu theo khung `template-casebook-database-sql.md`: truy vấn vi phạm mong đợi 0 dòng và đối chứng âm đã đỏ.

- **Bản chụp**: DS-02, SHA-256 e3fde5c1…
- **Engine**: PostgreSQL 18.7
- **Trạng thái**: mẫu của code mẫu; test ở `tests/test_reconciliation_example.py`

## INV-01. Tổng của mỗi hoá đơn bằng tổng unit_price × quantity các dòng của nó

- **Nguồn**: AC-2
- **Đối tượng**: bảng `invoice`, `invoice_line`
- **Đơn vị đếm**: hoá đơn (`invoice_id`); join một-nhiều nên gom theo `invoice_id` trước khi so
- **Trạng thái**: Đã duyệt

Truy vấn vi phạm (trả chỉ dòng sai; 0 dòng là đạt; fixture `neg` đọc và chạy đúng khối này):

```sql
select i.invoice_id, i.total, sum(l.unit_price * l.quantity) as lines_total
from public.invoice i
join public.invoice_line l on l.invoice_id = i.invoice_id
group by i.invoice_id, i.total
having i.total <> sum(l.unit_price * l.quantity)
```

Đối chứng âm (`neg(chinook, "INV-01", câu phá, tham số)`, trong savepoint của test):

| Bước | Thao tác | Mong đợi |
|---|---|---|
| 1 | Chạy truy vấn vi phạm trên dữ liệu | 0 dòng |
| 2 | Đặt `quantity` = 2 cho dòng `invoice_line` đầu tiên (mọi `quantity` của bản chụp là 1: ngoài miền dữ liệu gốc), chạy lại | Trả đúng hoá đơn của dòng đã sửa |
| 3 | Rollback savepoint | Truy vấn vi phạm lại trả 0 dòng; baseline không đổi |

- **TC**: TC-003 (kiểm trên dữ liệu và đối chứng âm trong cùng test)
- **Kết quả gần nhất**: chưa chạy
