"""
Module 02: Crawl Dữ Liệu Qua REST API Công Khai
Nội dung:
1. Gửi request lấy dữ liệu JSON từ API.
2. Trích xuất, chuẩn hóa và xử lý danh sách đối tượng an toàn.
"""

import sys
import requests
from typing import List, Dict, Any

if sys.platform.startswith("win"):
    sys.stdout.reconfigure(encoding="utf-8")


def fetch_posts(limit: int = 5) -> List[Dict[str, Any]]:
    """Crawl danh sách bài viết từ JSONPlaceholder API (Fake Online REST API)."""
    api_url = "https://jsonplaceholder.typicode.com/posts"
    params = {"_limit": limit}

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        "Accept": "application/json"
    }

    try:
        response = requests.get(api_url, params=params, headers=headers, timeout=10)
        response.raise_for_status()
        
        posts = response.json()
        print(f"[+] Thu thập thành công {len(posts)} bài viết từ API.")
        return posts
        
    except requests.exceptions.RequestException as e:
        print(f"[-] Lỗi khi gọi API: {e}")
        return []


def process_post_data(raw_posts: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Làm sạch và chọn lọc các trường dữ liệu cần thiết."""
    cleaned_data = []
    
    for item in raw_posts:
        # Sử dụng .get() để tránh KeyError nếu một trường nào đó bị thiếu
        cleaned_item = {
            "id": item.get("id"),
            "user_id": item.get("userId"),
            "title": item.get("title", "").strip().capitalize(),
            "short_body": item.get("body", "").replace("\n", " ")[:60] + "..."
        }
        cleaned_data.append(cleaned_item)
        
    return cleaned_data


if __name__ == "__main__":
    raw_posts = fetch_posts(limit=5)
    processed = process_post_data(raw_posts)

    print("\n--- DỮ LIỆU ĐÃ ĐƯỢC CHUẨN HÓA ---")
    for post in processed:
        print(f"[{post['id']}] {post['title']}")
        print(f"    Nội dung: {post['short_body']}")
