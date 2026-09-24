# 🚀 Web Scraping & Data Crawling Master Roadmap (Python)

Tài liệu và kho mã nguồn thực hành chuẩn chỉnh từ cơ bản đến nâng cao về **Web Scraping & Crawling** trong Python. Khóa học thực chiến này được thiết kế theo dạng từng module độc lập kèm theo code mẫu chạy được ngay, hướng dẫn lý thuyết (takenotes) và bài tập thực hành.

---

## 📚 Mục Lục Các Module (Curriculum Overview)

| Module | Tên Module | Nội Dung Trọng Tâm | Công Cụ & Thư Viện |
| :--- | :--- | :--- | :--- |
| **[01](./01_fundamentals_http_basics/)** | **HTTP & Requests Fundamentals** | Giao thức HTTP, GET/POST, Query params, Headers, User-Agent, Sessions & Cookies | `requests`, `urllib` |
| **[02](./02_api_scraping/)** | **API Scraping & Reverse Engineering** | Bắt API ẩn bằng DevTools Network, Crawl JSON API, Phân trang (Pagination), Auth token | `requests`, `json` |
| **[03](./03_html_parsing_bs4_xpath/)** | **HTML Parsing & Extraction** | Phân tích DOM, CSS Selectors, XPath, Bóc tách dữ liệu từ table & danh sách sản phẩm | `beautifulsoup4`, `lxml` |
| **[04](./04_dynamic_scraping_browser/)** | **Dynamic Websites (SPA/JavaScript)** | Xử lý trang web render bằng JavaScript, Infinite Scroll, Click tương tác, Login tự động | `playwright`, `selenium` |
| **[05](./05_concurrency_and_performance/)** | **High-Performance & Concurrency** | Tăng tốc độ crawl với Đa luồng (Multithreading) & Bất đồng bộ (Asyncio) | `concurrent.futures`, `httpx`, `asyncio` |
| **[06](./06_data_pipeline_and_storage/)** | **Data Pipeline & Storage** | Làm sạch dữ liệu, xử lý trùng lặp, xuất ra CSV, JSON và lưu trữ vào SQLite DB | `pandas`, `sqlite3` |
| **[07](./07_anti_bot_and_best_practices/)** | **Anti-Bot Defense & Production Patterns** | Vượt rào cản bot (Rate-limit, Proxies, User-Agent rotation, Retry backoff, Robots.txt) | `loguru`, `fake-useragent`, `tenacity` |

---

## 🛠️ Hướng Dẫn Cài Đặt Môi Trường (Setup Guide)

### 1. Tạo môi trường ảo (Virtual Environment)
Mở terminal tại thư mục gốc của project:

```bash
# Tạo virtual environment
python -m venv venv

# Kích hoạt trên Windows PowerShell:
.\venv\Scripts\Activate.ps1

# Hoặc trên Windows Command Prompt (cmd):
.\venv\Scripts\activate.bat

# Kích hoạt trên macOS/Linux:
source venv/bin/activate
```

### 2. Cài đặt các thư viện cần thiết
```bash
pip install -r requirements.txt
```

### 3. Cài đặt trình duyệt cho Playwright (dành cho Module 04)
```bash
playwright install chromium
```

---

## 🧭 Lộ Trình Học Tập (Recommended Learning Path)

```mermaid
flowchart TD
    A[01. HTTP & Requests Basics] --> B[02. API Scraping & Reverse Engineering]
    B --> C[03. HTML Parsing: BeautifulSoup & XPath]
    C --> D[04. Dynamic Browser Scraping: Playwright]
    D --> E[05. High Performance: Async & Multithreading]
    E --> F[06. Data Pipeline & SQLite Storage]
    F --> G[07. Production & Anti-Bot Defense]
```

1. **Hiểu bản chất trước**: Luôn ưu tiên kiểm tra xem trang web có API ngầm không (**Module 02**) trước khi cố gắng parse HTML (**Module 03**) hay mở trình duyệt tự động (**Module 04**). API luôn nhanh hơn từ 10 - 100 lần so với mở Browser!
2. **Thực hành từng file**: Trong mỗi module đều có file `README.md` giải thích cặn kẽ và các file `.py` có chú thích chi tiết kèm hàm `if __name__ == '__main__':` để chạy thử trực tiếp bằng lệnh: `python <tên_file>.py`.
3. **Theo dõi Output**: Dữ liệu sau khi crawl sẽ được xuất tự động vào thư mục `./data/`.

---

## ⚖️ Quy Tắc Đạo Đức & Pháp Lý Khi Thu Thập Dữ Liệu
- Luôn kiểm tra file `robots.txt` của website mục tiêu (ví dụ: `https://example.com/robots.txt`).
- Giới hạn tốc độ gửi request (`sleep` hoặc rate-limit semaphore) để không làm quá tải máy chủ đối phương (tránh tấn công DoS vô ý).
- Tôn trọng bản quyền dữ liệu và điều khoản dịch vụ (Terms of Service) của trang web.
