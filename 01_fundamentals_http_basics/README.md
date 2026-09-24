# Module 01: Nền Tảng Giao Thức HTTP & Thư Viện Requests

## 📖 1. Tổng Quan Về Giao Thức HTTP
Khi bạn duyệt web hoặc viết bot crawl dữ liệu, client (trình duyệt hoặc script Python) sẽ gửi **HTTP Request** tới server và nhận về **HTTP Response**.

```
[ Python Client / Browser ] -------- HTTP Request (Headers + Body) -------> [ Web Server ]
                            <------- HTTP Response (Status + Body) -------- 
```

### Các thành phần quan trọng của một HTTP Request:
1. **URL (Uniform Resource Locator)**: Địa chỉ endpoint (VD: `https://httpbin.org/get?category=books&page=1`)
   - **Query Parameters**: Phần sau dấu `?`, định dạng `key=value`, nối nhau bằng `&`.
2. **HTTP Method**:
   - `GET`: Yêu cầu lấy dữ liệu từ server (không có body tải lên).
   - `POST`: Gửi dữ liệu lên server (thường dùng khi đăng nhập, gửi form, tìm kiếm phức tạp).
   - `PUT / PATCH / DELETE`: Dùng trong thao tác cập nhật hoặc xóa tài nguyên qua API.
3. **HTTP Headers**: Metadata gửi kèm request:
   - `User-Agent`: Cho server biết danh tính client (Chrome, Firefox hay Python script). **Rất quan trọng để tránh bị chặn 403 Forbidden!**
   - `Referer`: Trang web trước đó đã dẫn bạn tới URL này.
   - `Accept` / `Content-Type`: Định dạng dữ liệu gửi đi hoặc mong muốn nhận về (`application/json`, `text/html`, ...).
   - `Cookie`: Chuỗi lưu trữ phiên làm việc, đăng nhập hoặc tracking.

### Các HTTP Status Code cần nhớ:
- **2xx (Thành công)**:
  - `200 OK`: Request thành công, dữ liệu trả về hợp lệ.
- **3xx (Chuyển hướng - Redirection)**:
  - `301 Moved Permanently`: URL đã chuyển vĩnh viễn sang địa chỉ mới.
  - `302 Found`: Chuyển hướng tạm thời.
- **4xx (Lỗi Client)**:
  - `400 Bad Request`: Sai tham số truyền vào.
  - `401 Unauthorized`: Chưa đăng nhập hoặc thiếu token.
  - `403 Forbidden`: Bị chặn (thường do thiếu User-Agent, bị chặn IP bot hoặc không có quyền).
  - `404 Not Found`: Không tìm thấy trang/endpoint.
  - `429 Too Many Requests`: Gửi request quá nhanh/nhiều trong thời gian ngắn (Rate-limited).
- **5xx (Lỗi Server)**:
  - `500 Internal Server Error`: Lỗi logic backend máy chủ.
  - `503 Service Unavailable`: Máy chủ quá tải hoặc đang bảo trì.

---

## 💻 2. Các Bài Thực Hành Trong Module

1. **`01_basic_requests.py`**:
   - Gửi GET và POST request.
   - Truyền query parameters an toàn bằng `params={...}`.
   - Bắt lỗi mạng với `try...except requests.exceptions.RequestException`.
   - Kiểm tra status code với `response.raise_for_status()`.

2. **`02_headers_user_agent.py`**:
   - Tùy biến `Headers` giả lập trình duyệt thật.
   - Xử lý lỗi `403 Forbidden` khi website chặn bot mặc định của Python.
   - Cách xoay vòng (rotate) `User-Agent`.

3. **`03_session_and_cookies.py`**:
   - Sử dụng `requests.Session()` để tái sử dụng TCP connection (tăng tốc 2-3 lần).
   - Duy trì trạng thái đăng nhập và cookies xuyên suốt các requests.
   - Cài đặt timeout và cấu hình retry tự động khi rớt mạng.

---

## 🎯 Cách Chạy Code
```bash
python 01_fundamentals_http_basics/01_basic_requests.py
python 01_fundamentals_http_basics/02_headers_user_agent.py
python 01_fundamentals_http_basics/03_session_and_cookies.py
```
