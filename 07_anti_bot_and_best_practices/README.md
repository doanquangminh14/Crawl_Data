# Module 07: Kỹ Thuật Vượt Rào Cản Anti-Bot & Mô Hình Crawler Chuẩn Doanh Nghiệp

## 🛡️ 1. Các Cơ Chế Chống Bot Thường Gặp
1. **IP Rate Limiting**: Chặn IP nếu phát hiện quá nhiều request trong 1 giây / 1 phút (Thường trả về mã `429 Too Many Requests` hoặc `403 Forbidden`).
2. **User-Agent Filtering**: Chặn các client có User-Agent mặc định như `python-requests`, `curl`, `Go-http-client`.
3. **CAPTCHA / Cloudflare Turnstile / reCAPTCHA**: Thử thách xác thực người dùng thật khi có dấu hiệu bất thường.
4. **Browser Fingerprinting / TLS Fingerprinting (JA3/JA4)**: Nhận diện chữ ký bảo mật ở tầng mạng TCP/TLS.
5. **Honeypot Links**: Đặt link ẩn mà mắt người dùng không thấy nhưng bot tự động click vào để phát hiện và ban bot.

---

## 💡 2. Chiến Lược Phòng Thủ & Giải Pháp

```
[ Crawler Script ] 
       ↓ (1. Fake / Rotating User-Agent & Headers)
[ Proxy Pool / Rotating Proxies ] 
       ↓ (2. Phân tán địa chỉ IP)
[ Exponential Backoff Retry ] 
       ↓ (3. Thử lại có giãn cách thời gian khi gặp lỗi 429/5xx)
[ Random Delays ] 
       ↓ (4. Mô phỏng hành vi lướt web tự nhiên của con người)
[ Target Server ]
```

- **Xoay vòng Proxy (Rotating Proxies)**: Sử dụng Proxy dân cư (Residential Proxies) hoặc Datacenter Proxies để đổi IP liên tục.
- **Random Sleep**: Thay vì `time.sleep(1)`, hãy dùng `time.sleep(random.uniform(1.2, 3.5))`.
- **Exponential Backoff**: Khi gặp lỗi 429 hoặc lỗi server, hãy đợi 2s -> 4s -> 8s -> 16s trước khi thử lại thay vì spam liên tục.
- **Giữ cấu trúc Logging chuẩn mực**: Ghi log lỗi chi tiết ra file để theo dõi tình trạng crawler 24/7 mà không làm crash ứng dụng.

---

## 💻 Các Bài Thực Hành Trong Module

1. **`01_resilient_crawler_pattern.py`**:
   - Thiết kế Class Crawler chuẩn OOP (Object-Oriented Programming).
   - Tích hợp User-Agent ngẫu nhiên (`fake-useragent`), Quản lý Session, Retry Backoff, cấu hình Proxy và Logging chuyên nghiệp.

---

## 🎯 Cách Chạy Code
```bash
python 07_anti_bot_and_best_practices/01_resilient_crawler_pattern.py
```
