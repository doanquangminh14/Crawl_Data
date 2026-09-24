# Module 06: Chuỗi Xử Lý Dữ Liệu & Lưu Trữ (Data Pipeline & Storage)

## 📦 1. Tầm Quan Trọng Của Data Pipeline
Sau khi cào dữ liệu thô (Raw Data), nếu chỉ in ra màn hình hoặc lưu bừa bãi sẽ gặp các vấn đề:
1. **Dữ liệu bị bẩn (Dirty Data)**: Khoảng trắng thừa `\n\t`, định dạng giá tiền dính chữ `25.000.000 đ`, ngày tháng sai định dạng.
2. **Dữ liệu trùng lặp (Duplicates)**: Cào nhiều trang bị trùng các bài viết hot hoặc sản phẩm nổi bật.
3. **Mất mát khi gặp sự cố crash**: Nếu crawl 10,000 trang mà script bị lỗi ở trang 9,999, toàn bộ dữ liệu trong RAM sẽ biến mất nếu không lưu theo batch (lô) hoặc lưu vào Database.

---

## 🗄️ Các Dạng Lưu Trữ Phổ Biến

```
[ Raw Scraped Items ] 
        ↓
[ Data Cleaning & Normalization ]
        ↓
[ Deduplication (Loại bỏ trùng lặp) ]
        ↓
  ------------------------------------
  ↓                ↓                 ↓
[ JSON File ]   [ CSV / Excel ]   [ SQLite / PostgreSQL DB ]
```

1. **JSON (`.json`)**: Thích hợp cho cấu trúc dữ liệu lồng nhau phức tạp (Nested structures).
2. **CSV / Excel (`.csv`, `.xlsx`)**: Thích hợp để xem nhanh, làm báo cáo Excel hoặc đưa vào phân tích dữ liệu với Pandas.
3. **SQLite (`.sqlite`, `.db`)**: Cơ sở dữ liệu quan hệ SQL nhúng sẵn trong Python, không cần cài đặt server, hỗ trợ câu lệnh `INSERT OR IGNORE` hoặc `ON CONFLICT DO UPDATE` (Upsert) cực kỳ hiệu quả để chống trùng lặp.

---

## 💻 Các Bài Thực Hành Trong Module

1. **`01_export_json_csv.py`**:
   - Chuẩn hóa text & số, loại bỏ trùng lặp bằng `Set` / `Dict`.
   - Xuất dữ liệu ra file JSON (hỗ trợ Tiếng Việt `ensure_ascii=False`) và CSV bằng Pandas.

2. **`02_sqlite_database_storage.py`**:
   - Tạo bảng SQLite tự động nếu chưa có.
   - Thao tác chèn dữ liệu hàng loạt (`executemany`).
   - Kỹ thuật Upsert (Chống trùng lặp theo khóa chính `UNIQUE`).

---

## 🎯 Cách Chạy Code
```bash
python 06_data_pipeline_and_storage/01_export_json_csv.py
python 06_data_pipeline_and_storage/02_sqlite_database_storage.py
```
