"""
Module 01: Tùy biến HTTP Headers & User-Agent
Nội dung:
1. Tại sao cần Headers trong Web Scraping?
2. Giả lập trình duyệt (Chrome/Safari/Firefox) với User-Agent chuẩn.
3. Cách xoay vòng (Rotate) User-Agent ngẫu nhiên.
"""

import sys
import random
import requests

if sys.platform.startswith("win"):
    sys.stdout.reconfigure(encoding="utf-8")

# Danh sách một số User-Agent phổ biến của các trình duyệt thật
USER_AGENTS = [
    # Chrome Windows
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    # Chrome macOS
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    # Firefox Windows
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:125.0) Gecko/20100101 Firefox/125.0",
    # Safari macOS
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_4_1) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.4.1 Safari/605.1.15",
    # Edge Windows
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36 Edg/124.0.0.0"
]


def get_random_headers():
    """Tạo bộ HTTP Headers hoàn chỉnh mô phỏng trình duyệt người dùng thật."""
    return {
        "User-Agent": random.choice(USER_AGENTS),
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8",
        "Accept-Language": "vi-VN,vi;q=0.9,en-US;q=0.8,en;q=0.7",
        "Accept-Encoding": "gzip, deflate, br",
        "DNT": "1",  # Do Not Track
        "Connection": "keep-alive",
        "Upgrade-Insecure-Requests": "1",
        "Sec-Fetch-Dest": "document",
        "Sec-Fetch-Mode": "navigate",
        "Sec-Fetch-Site": "none",
        "Sec-Fetch-User": "?1"
    }


def compare_default_vs_custom_headers():
    """So sánh request mặc định của thư viện requests với request có custom headers."""
    url = "https://httpbin.org/headers"

    print("=" * 60)
    print("1. GỬI REQUEST VỚI HEADERS MẶC ĐỊNH CỦA PYTHON REQUESTS")
    print("=" * 60)
    resp_default = requests.get(url)
    print("[!] Headers mà server nhìn thấy:")
    print(resp_default.text)
    # Lưu ý: Mặc định User-Agent sẽ là "python-requests/2.x.x".
    # Rất nhiều website chặn ngay lập tức nếu thấy User-Agent này (trả về 403 Forbidden).

    print("=" * 60)
    print("2. GỬI REQUEST VỚI HEADERS ĐƯỢC GIẢ LẬP TRÌNH DUYỆT THẬT")
    print("=" * 60)
    custom_headers = get_random_headers()
    resp_custom = requests.get(url, headers=custom_headers)
    print("[!] Headers mà server nhìn thấy sau khi tùy biến:")
    print(resp_custom.text)


if __name__ == "__main__":
    compare_default_vs_custom_headers()
