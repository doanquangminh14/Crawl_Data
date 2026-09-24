# Module 02: Bóc Tách & Thu Thập Dữ Liệu Qua API (API Scraping)

## 🎯 Tại Sao Nên Ưu Tiên API Scraping?
Khi làm việc với các trang web hiện đại (Single Page Application - SPA, React, Vue, Next.js, Angular):
- Dữ liệu hiển thị trên giao diện không nằm sẵn trong mã nguồn HTML thô.
- Trình duyệt sẽ gửi các HTTP Request ngầm (Ajax / Fetch / XHR) để lấy dữ liệu dạng **JSON** từ Backend rồi mới render ra giao diện.
- **Nếu bạn bắt được API ngầm này, bạn có thể lấy dữ liệu thô dạng JSON trực tiếp:**
  - ⚡ **Tốc độ nhanh gấp 10 - 50 lần** so với việc render bằng Selenium/Playwright.
  - 🎯 **Dữ liệu chuẩn cấu trúc (Structured Data)**, không cần bóc tách CSS/XPath phức tạp.
  - 💾 **Tiết kiệm tài nguyên RAM, CPU và băng thông mạng**.

---

## 🔍 Hướng Dẫn Bắt API Ẩn Bằng Chrome DevTools (F12)

```
[ Mở Website ] -> [ Bấm F12 ] -> [ Tab Network ] -> [ Lọc Fetch/XHR ] -> [ Tương tác với trang (Cuộn / Phân trang / Tìm kiếm) ]
```

1. Mở trang web cần crawl trên trình duyệt (Chrome/Edge/Firefox).
2. Nhấn phím `F12` (hoặc chuột phải -> `Inspect / Kiểm tra`).
3. Chọn thẻ **Network** (Mạng).
4. Nhấn vào bộ lọc **Fetch/XHR**.
5. Nhấn `Ctrl + R` (hoặc F5) để tải lại trang, hoặc thực hiện thao tác (chuyển trang, gõ tìm kiếm, bấm nút xem thêm).
6. Quan sát danh sách các request xuất hiện:
   - Nhấn vào từng request, xem tab **Preview** hoặc **Response** xem có chứa JSON dữ liệu bạn cần hay không.
   - Khi tìm thấy đúng API, chuyển sang tab **Headers**:
     - **Request URL**: Địa chỉ endpoint API.
     - **Request Method**: `GET` hay `POST`.
     - **Query String Parameters / Payload**: Tham số phân trang, bộ lọc, từ khóa.
     - **Request Headers**: Cần lưu ý các trường như `Authorization`, `x-api-key`, `User-Agent`, `Referer`, `Cookie`.
7. **Mẹo cực hay**: Chuột phải vào request đó trong Network tab -> Chọn **Copy** -> **Copy as cURL (bash)** hoặc **Copy as fetch**.

---

## 💻 Các Bài Thực Hành Trong Module

1. **`01_public_rest_api.py`**:
   - Gọi REST API công khai, parse JSON trả về thành Python `dict` / `list`.
   - Trích xuất các trường dữ liệu quan trọng an toàn với phương thức `.get()`.

2. **`02_paginated_api_crawl.py`**:
   - Xử lý các dạng phân trang API phổ biến:
     - Dạng `page` & `limit` (Ví dụ: `?page=1&limit=20`, `?page=2&limit=20`...).
     - Dạng `offset` & `limit` (Ví dụ: `?offset=0&limit=50`, `?offset=50&limit=50`...).
     - Dạng `cursor-based` / `next_page_token`.
   - Cơ chế dừng crawl thông minh khi hết dữ liệu (Empty data hoặc reached max page).

3. **`03_authenticated_api_crawl.py`**:
   - Gọi API yêu cầu Bearer Token, API Key hoặc Custom Signature Header.
   - Mô phỏng request POST payload JSON phức tạp có bộ lọc.

---

## 🎯 Cách Chạy Code
```bash
python 02_api_scraping/01_public_rest_api.py
python 02_api_scraping/02_paginated_api_crawl.py
python 02_api_scraping/03_authenticated_api_crawl.py
```
