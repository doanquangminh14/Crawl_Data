# Module 05: Tối Ưu Hiệu Năng & Thu Thập Dữ Liệu Đồng Thời (Concurrency)

## ⚡ 1. Bài Toán Hiệu Năng Trong Web Scraping
Khi bạn cần cào 1,000 trang:
- Nếu chạy tuần tự (Synchronous): Mỗi request mất 0.5s -> Bạn cần `1,000 x 0.5s = 500 giây (~8.3 phút)`.
- Nếu dùng **Đa luồng (ThreadPoolExecutor)** hoặc **Bất đồng bộ (Asyncio + HTTPX)**: Chạy song song 20-50 kết nối -> Chỉ mất `~15 - 30 giây`!

```
Tuần tự (Sync):  [Req 1] ---> [Req 2] ---> [Req 3] ---> [Req 4]  (Tổng thời gian dài)

Song song (Async):
[Req 1] ------------>
[Req 2] ------------>
[Req 3] ------------>   (Hoàn thành cùng lúc)
[Req 4] ------------>
```

---

## ⚖️ So Sánh: Multithreading vs Asyncio

| Tiêu Chí | Multithreading (`ThreadPoolExecutor`) | Asynchronous (`asyncio` + `httpx`) |
| :--- | :--- | :--- |
| **Mô hình** | Đa luồng của Hệ điều hành | Single-thread Non-blocking Event Loop |
| **Độ khó code** | Rất dễ, dùng chung code `requests` cũ | Cần cú pháp `async / await` |
| **Tiêu tốn RAM** | Cao hơn (mỗi thread tốn stack memory riêng) | Cực kỳ nhẹ, có thể chạy hàng nghìn coroutine |
| **Tốc độ tối đa** | Tốt cho 10 - 30 threads đồng thời | Tuyệt đỉnh cho 50 - 500+ requests đồng thời |
| **Kiểm soát tốc độ** | Khó quản lý Rate-limit hơn | Rất dễ kiểm soát bằng `asyncio.Semaphore` |

---

## 💻 Các Bài Thực Hành Trong Module

1. **`01_multithreading_crawler.py`**:
   - Sử dụng `concurrent.futures.ThreadPoolExecutor` chuẩn của Python.
   - Quản lý thanh tiến trình với `tqdm`.
   - Thu gom kết quả với `as_completed()`.

2. **`02_async_httpx_crawler.py`**:
   - Sử dụng `httpx.AsyncClient` kết hợp `asyncio.gather`.
   - Giới hạn số lượng request song song bằng `asyncio.Semaphore` để không bị server block IP.

---

## 🎯 Cách Chạy Code
```bash
python 05_concurrency_and_performance/01_multithreading_crawler.py
python 05_concurrency_and_performance/02_async_httpx_crawler.py
```
