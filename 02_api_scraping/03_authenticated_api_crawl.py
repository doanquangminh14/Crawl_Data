"""
Module 02: Crawl API Có Xác Thực & Header Bảo Mật (Token, Auth, POST Payload)
Nội dung:
1. Cách truyền Bearer Token, API Key hoặc Custom Token vào Headers.
2. Cách gửi POST JSON Payload phức tạp (Filter, Sort, Nested Query).
"""

import sys
import requests
import json
from typing import Dict, Any

if sys.platform.startswith("win"):
    sys.stdout.reconfigure(encoding="utf-8")


def demo_authenticated_post_api():
    """
    Demo gửi request đến API yêu cầu Header xác thực (Bearer Token)
    và Body lọc dữ liệu phức tạp.
    """
    url = "https://httpbin.org/post"

    # Giả định một token thu được sau khi đăng nhập hoặc lấy từ DevTools Network
    auth_token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.sample_payload.fake_signature"

    # Headers chuẩn khi gọi API nội bộ của các trang thương mại điện tử / mạng xã hội
    headers = {
        "Authorization": f"Bearer {auth_token}",
        "x-requested-with": "XMLHttpRequest",
        "Content-Type": "application/json",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        "Referer": "https://example-shop.com/products",
        "Origin": "https://example-shop.com"
    }

    # Payload lọc dữ liệu phức tạp
    search_payload: Dict[str, Any] = {
        "query": "bàn phím cơ",
        "filters": {
            "category_id": 105,
            "price_range": {"min": 500000, "max": 2500000},
            "brand": ["Keychron", "Akko", "Logitech"],
            "in_stock": True
        },
        "sort": {"field": "rating", "order": "desc"},
        "page": 1,
        "page_size": 20
    }

    print("=" * 60)
    print("DEMO GỬI REQUEST API AUTHENTICATED & POST PAYLOAD")
    print("=" * 60)

    try:
        response = requests.post(url, headers=headers, json=search_payload, timeout=10)
        response.raise_for_status()
        
        result = response.json()
        print("[+] Trạng thái gửi thành công (200 OK)")
        print("[+] Server đã nhận Headers Authorization:")
        print(f"    {result.get('headers', {}).get('Authorization')}")
        
        print("\n[+] Server đã nhận Body Payload:")
        print(json.dumps(result.get("json"), indent=2, ensure_ascii=False))

    except requests.exceptions.RequestException as err:
        print(f"[-] Lỗi khi gọi API: {err}")


if __name__ == "__main__":
    demo_authenticated_post_api()
