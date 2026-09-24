# Module 04: Cào Dữ Liệu Web Động Bằng Trình Duyệt Tự Động (Playwright)

## 📖 1. Tại Sao & Khi Nào Cần Sử Dụng Playwright?
Khi một website:
1. Render hoàn toàn bằng client-side JavaScript phức tạp mà không có API JSON đơn giản.
2. Yêu cầu hành vi tương tác thực của người dùng (Bấm nút "Tải thêm", Cuộn trang vô tận - Infinite Scroll, Chọn dropdown, Tắt popup).
3. Đòi hỏi vượt qua một số bài kiểm tra bot đơn giản của trình duyệt.

**Playwright** là công cụ tự động hóa trình duyệt thế hệ mới của Microsoft (vượt trội hơn Selenium về tốc độ, hỗ trợ auto-wait thông minh và API hiện đại).

---

## ⚙️ Cài Đặt Ban Đầu Cho Playwright
Trước khi chạy các file trong module này, bạn cần tải trình duyệt Chromium:
```bash
playwright install chromium
```

---

## 💻 Các Bài Thực Hành Trong Module

1. **`01_playwright_basics.py`**:
   - Khởi tạo Browser & Page ở chế độ không đầu (Headless) hoặc có giao diện (`headless=False`).
   - Điều hướng tới URL, chờ phần tử xuất hiện (`wait_for_selector`).
   - Trích xuất text và chụp ảnh màn hình (Screenshot).

2. **`02_infinite_scroll_crawler.py`**:
   - Xử lý kỹ thuật cuộn trang vô tận (Infinite Scroll) giống Facebook, TikTok, Shopee.
   - Theo dõi sự thay đổi chiều cao trang (`scroll_height`) để biết khi nào cuộn đến đáy.

3. **`03_form_submission_bypass.py`**:
   - Điền form tự động (`fill`), chọn checkbox, bấm nút đăng nhập (`click`).
   - Xử lý tắt các Pop-up quảng cáo bất chợt xuất hiện.

---

## 🎯 Cách Chạy Code
```bash
python 04_dynamic_scraping_browser/01_playwright_basics.py
python 04_dynamic_scraping_browser/02_infinite_scroll_crawler.py
python 04_dynamic_scraping_browser/03_form_submission_bypass.py
```
