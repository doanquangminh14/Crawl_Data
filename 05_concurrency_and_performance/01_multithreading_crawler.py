"""
Module 05: Thu Thập Dữ Liệu Song Song Bằng Multithreading (ThreadPoolExecutor)
Nội dung:
1. Sử dụng concurrent.futures.ThreadPoolExecutor để cào hàng chục URL cùng lúc.
2. Quản lý luồng an toàn, bắt ngoại lệ cho từng thread riêng biệt.
3. Đo thời gian hoàn thành để thấy rõ sự khác biệt tốc độ.
"""

import sys
import time
import requests
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import Dict, Any, Optional

if sys.platform.startswith("win"):
    sys.stdout.reconfigure(encoding="utf-8")

URL_LIST = [
    f"https://jsonplaceholder.typicode.com/posts/{i}"
    for i in range(1, 21)  # 20 URLs để test tốc độ
]


def fetch_single_url(url: str) -> Optional[Dict[str, Any]]:
    """Hàm tải 1 URL đơn lẻ được chạy bên trong mỗi Thread."""
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            data = response.json()
            return {
                "id": data.get("id"),
                "title": data.get("title")[:30] + "...",
                "status": "SUCCESS"
            }
    except Exception as e:
        return {"url": url, "error": str(e), "status": "FAILED"}
    return None


def run_sequential_crawl():
    """Chạy tuần tự từng URL (Cách truyền thống, chậm)."""
    print("--- 1. BẮT ĐẦU CHẠY TUẦN TỰ (SEQUENTIAL) ---")
    start = time.time()
    results = []
    for url in URL_LIST:
        res = fetch_single_url(url)
        if res:
            results.append(res)
    duration = time.time() - start
    print(f"[✓] Chạy tuần tự hoàn thành trong: {duration:.2f} giây (Tổng: {len(results)} items).\n")


def run_multithreaded_crawl(max_workers: int = 10):
    """Chạy song song bằng ThreadPoolExecutor (Tốc độ cao)."""
    print(f"--- 2. BẮT ĐẦU CHẠY ĐA LUỒNG (MULTITHREADING: {max_workers} WORKERS) ---")
    start = time.time()
    results = []

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        # Gửi tất cả các task vào pool
        future_to_url = {executor.submit(fetch_single_url, url): url for url in URL_LIST}

        # Lấy kết quả ngay khi bất kỳ thread nào hoàn thành xong
        for future in as_completed(future_to_url):
            try:
                data = future.result()
                if data:
                    results.append(data)
            except Exception as exc:
                print(f"[-] Thread sinh ngoại lệ: {exc}")

    duration = time.time() - start
    print(f"[✓] Chạy đa luồng hoàn thành trong: {duration:.2f} giây (Tổng: {len(results)} items).")


if __name__ == "__main__":
    print("=" * 60)
    print("SO SÁNH TỐC ĐỘ: CHẠY TUẦN TỰ VS MULTITHREADING")
    print("=" * 60)
    run_sequential_crawl()
    run_multithreaded_crawl(max_workers=10)
