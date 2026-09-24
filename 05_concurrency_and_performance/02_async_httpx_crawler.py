"""
Module 05: Thu Thập Dữ Liệu Bất Đồng Bộ Với Asyncio & HTTPX
Nội dung:
1. Sử dụng httpx.AsyncClient để thực hiện hàng trăm Non-blocking I/O requests.
2. Kiểm soát tải và Rate-limit với asyncio.Semaphore.
"""

import sys
import asyncio
import time
import httpx
from typing import List, Dict, Any

if sys.platform.startswith("win"):
    sys.stdout.reconfigure(encoding="utf-8")

URL_LIST = [
    f"https://jsonplaceholder.typicode.com/todos/{i}"
    for i in range(1, 26)  # 25 tasks
]


async def fetch_task(
    client: httpx.AsyncClient,
    semaphore: asyncio.Semaphore,
    url: str
) -> Dict[str, Any]:
    """Tải một task bất đồng bộ, sử dụng semaphore để giới hạn số kết nối cùng lúc."""
    async with semaphore:
        try:
            response = await client.get(url, timeout=10.0)
            if response.status_code == 200:
                data = response.json()
                return {
                    "id": data.get("id"),
                    "title": data.get("title"),
                    "completed": data.get("completed"),
                    "status": "SUCCESS"
                }
        except Exception as e:
            return {"url": url, "error": str(e), "status": "FAILED"}
    return {}


async def main_async_crawler(concurrency_limit: int = 5) -> List[Dict[str, Any]]:
    """Hàm điều phối chính cho hệ thống crawl Async."""
    print("=" * 60)
    print(f"BẮT ĐẦU CRAWL ASYNCIO + HTTPX (GIỚI HẠN {concurrency_limit} KẾT NỐI ĐỒNG THỜI)")
    print("=" * 60)
    
    start_time = time.time()
    semaphore = asyncio.Semaphore(concurrency_limit)
    
    # Sử dụng AsyncClient với connection pooling tối ưu
    limits = httpx.Limits(max_keepalive_connections=20, max_connections=50)
    async with httpx.AsyncClient(limits=limits) as client:
        # Tạo danh sách các coroutine tasks
        tasks = [
            fetch_task(client, semaphore, url)
            for url in URL_LIST
        ]

        # Chạy đồng thời toàn bộ tasks với asyncio.gather
        results = await asyncio.gather(*tasks)

    duration = time.time() - start_time
    valid_results = [r for r in results if r and r.get("status") == "SUCCESS"]

    print(f"[✓] Đã crawl thành công {len(valid_results)}/{len(URL_LIST)} items.")
    print(f"[✓] Tổng thời gian thực thi: {duration:.2f} giây.")
    return valid_results


if __name__ == "__main__":
    asyncio.run(main_async_crawler(concurrency_limit=8))
