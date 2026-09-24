"""
Module 02: Crawl Dữ Liệu API Đa Trang (Pagination)
Nội dung:
1. Xử lý phân trang dạng page/limit hoặc offset/limit.
2. Tự động nhận diện khi nào hết dữ liệu để dừng vòng lặp.
3. Thêm độ trễ ngẫu nhiên (delay) giữa các trang để chống chặn.
"""

import sys
import time
import random
import requests
from typing import List, Dict, Any

if sys.platform.startswith("win"):
    sys.stdout.reconfigure(encoding="utf-8")


def crawl_quotes_api(max_pages: int = 5) -> List[Dict[str, Any]]:
    """
    Crawl danh sách danh ngôn từ API mẫu có phân trang.
    Endpoint demo: https://dummyjson.com/quotes
    Phân trang sử dụng: skip (offset) và limit.
    """
    base_url = "https://dummyjson.com/quotes"
    limit_per_page = 10
    current_page = 1
    all_quotes = []

    session = requests.Session()
    session.headers.update({
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        "Accept": "application/json"
    })

    print(f"[*] Bắt đầu crawl dữ liệu phân trang (Tối đa: {max_pages} trang)...")

    while current_page <= max_pages:
        skip = (current_page - 1) * limit_per_page
        params = {
            "limit": limit_per_page,
            "skip": skip
        }

        print(f"\n[+] Đang tải Trang {current_page} (skip={skip}, limit={limit_per_page})...")
        
        try:
            response = session.get(base_url, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            quotes = data.get("quotes", [])
            total_records = data.get("total", 0)

            # Điều kiện dừng 1: Không còn dữ liệu trả về từ server
            if not quotes:
                print("[!] Server trả về danh sách rỗng -> Đã đến trang cuối.")
                break

            for q in quotes:
                all_quotes.append({
                    "id": q.get("id"),
                    "author": q.get("author"),
                    "quote": q.get("quote")
                })

            print(f"    -> Đã lấy {len(quotes)} items (Tổng tích lũy: {len(all_quotes)}/{total_records})")

            # Điều kiện dừng 2: Tổng số lượng đã lấy đủ tổng số bản ghi server có
            if len(all_quotes) >= total_records:
                print("[!] Đã thu thập toàn bộ dữ liệu trên hệ thống!")
                break

            current_page += 1

            # QUAN TRỌNG: Nghỉ một khoảng thời gian ngẫu nhiên giữa các trang (0.5s - 1.5s)
            # Tránh gửi dồn dập khiến server kích hoạt rate-limit (429) hoặc chặn IP.
            delay = random.uniform(0.5, 1.2)
            time.sleep(delay)

        except requests.exceptions.RequestException as e:
            print(f"[-] Lỗi khi tải trang {current_page}: {e}")
            break

    print(f"\n[✓] Hoàn thành crawl. Tổng cộng thu được {len(all_quotes)} bản ghi.")
    return all_quotes


if __name__ == "__main__":
    results = crawl_quotes_api(max_pages=3)
    print("\n--- MẪU 3 KẾT QUẢ ĐẦU TIÊN ---")
    for item in results[:3]:
        print(f"- \"{item['quote']}\" (Tác giả: {item['author']})")
