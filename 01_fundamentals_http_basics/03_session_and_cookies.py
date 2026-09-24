"""
Module 01: requests.Session và Quản Lý Cookies
Nội dung:
1. Tại sao nên dùng requests.Session thay vì requests.get trực tiếp?
   - Giữ kết nối TCP (Connection Pooling / Keep-Alive) -> Tăng tốc độ đáng kể.
   - Tự động lưu trữ và gửi kèm Cookies qua các request liên tiếp.
2. Thiết lập cơ chế Retry tự động với HTTPAdapter khi mạng chập chờn.
"""

import sys
import requests
from urllib3.util import Retry
from requests.adapters import HTTPAdapter

if sys.platform.startswith("win"):
    sys.stdout.reconfigure(encoding="utf-8")


def create_resilient_session() -> requests.Session:
    """Khởi tạo một requests.Session có sẵn cơ chế retry và headers mặc định."""
    session = requests.Session()

    # Cấu hình retry: Thử lại 3 lần nếu gặp mã lỗi 429, 500, 502, 503, 504
    # backoff_factor=1 nghĩa là: đợi 1s -> 2s -> 4s giữa các lần retry
    retries = Retry(
        total=3,
        backoff_factor=1,
        status_forcelist=[429, 500, 502, 503, 504],
        raise_on_status=False
    )
    
    adapter = HTTPAdapter(max_retries=retries)
    session.mount("http://", adapter)
    session.mount("https://", adapter)

    # Gán headers dùng chung cho toàn bộ các request sau này
    session.headers.update({
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
        "Accept-Language": "vi-VN,vi;q=0.9,en-US;q=0.8,en;q=0.7"
    })
    
    return session


def demo_cookie_persistence():
    """Demo việc lưu trữ Cookies tự động giữa các request liên tiếp."""
    print("=" * 60)
    print("DEMO QUẢN LÝ COOKIES TỰ ĐỘNG VỚI SESSION")
    print("=" * 60)

    session = create_resilient_session()

    # Bước 1: Gọi endpoint tạo cookie (mô phỏng login hoặc set session id)
    set_cookie_url = "https://httpbin.org/cookies/set?user_token=secret_12345&theme=dark"
    print("[1] Gửi request để Server cấp Cookie...")
    session.get(set_cookie_url, timeout=10)

    # Kiểm tra cookies hiện có trong Session
    print("[+] Cookies đang lưu trong Session:")
    for name, value in session.cookies.items():
        print(f"    -> {name}: {value}")

    # Bước 2: Gọi một endpoint khác kiểm tra xem server có nhận được cookies không
    check_cookie_url = "https://httpbin.org/cookies"
    print("\n[2] Gửi request kiểm tra xem Cookies có tự động gửi đi không...")
    resp = session.get(check_cookie_url, timeout=10)
    print("[+] Dữ liệu Server nhận được:")
    print(resp.json())


if __name__ == "__main__":
    demo_cookie_persistence()
