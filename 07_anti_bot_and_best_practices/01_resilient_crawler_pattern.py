"""
Module 07: Mẫu Thiết Kế Crawler Chuẩn Chuyên Nghiệp (Production-Grade Resilient Crawler)
Nội dung:
1. Thiết kế Hướng đối tượng (OOP) tái sử dụng cao.
2. Tự động xoay vòng User-Agent, hỗ trợ cấu hình Proxy pool.
3. Cơ chế Exponential Backoff Retry khi gặp lỗi 429 hoặc 5xx.
4. Ghi nhận nhật ký (Logging) tường minh.
"""

import sys
import time
import random
import logging
import requests
from typing import Optional, Dict, Any

if sys.platform.startswith("win"):
    sys.stdout.reconfigure(encoding="utf-8")

# Cấu hình logging chuyên nghiệp
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%H:%M:%S"
)
logger = logging.getLogger("ProductionCrawler")


class ResilientCrawler:
    def __init__(
        self,
        proxy_url: Optional[str] = None,
        max_retries: int = 3,
        timeout: int = 10,
        rate_limit_delay: tuple = (0.8, 2.0)
    ):
        """
        Khởi tạo Crawler với đầy đủ tính năng chống chặn.
        :param proxy_url: Địa chỉ Proxy nếu có (VD: 'http://user:pass@proxy.com:8080')
        :param max_retries: Số lần thử lại tối đa khi gặp lỗi mạng/máy chủ
        :param timeout: Thời gian chờ tối đa cho 1 request (giây)
        :param rate_limit_delay: Khoảng thời gian nghỉ ngẫu nhiên (min_sec, max_sec)
        """
        self.max_retries = max_retries
        self.timeout = timeout
        self.rate_limit_delay = rate_limit_delay
        self.proxy_url = proxy_url
        self.session = requests.Session()

        # Danh sách User-Agents
        self.user_agents = [
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:125.0) Gecko/20100101 Firefox/125.0"
        ]

        if self.proxy_url:
            self.session.proxies = {
                "http": self.proxy_url,
                "https": self.proxy_url
            }

    def _get_random_headers(self) -> Dict[str, str]:
        """Tạo headers ngẫu nhiên cho từng request."""
        return {
            "User-Agent": random.choice(self.user_agents),
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "vi,en-US;q=0.9,en;q=0.8",
            "Connection": "keep-alive"
        }

    def fetch(self, url: str, method: str = "GET", **kwargs) -> Optional[requests.Response]:
        """
        Gửi request với cơ chế Exponential Backoff Retry và Rate Limiting.
        """
        delay = random.uniform(*self.rate_limit_delay)
        time.sleep(delay)

        for attempt in range(1, self.max_retries + 1):
            try:
                headers = self._get_random_headers()
                if "headers" in kwargs:
                    headers.update(kwargs.pop("headers"))

                logger.info(f"Đang gửi [{method}] tới: {url} (Lần thử {attempt}/{self.max_retries})")
                
                response = self.session.request(
                    method=method,
                    url=url,
                    headers=headers,
                    timeout=self.timeout,
                    **kwargs
                )

                # Nếu bị rate limit hoặc server error -> Cần retry
                if response.status_code in [429, 500, 502, 503, 504]:
                    backoff_wait = 2 ** attempt
                    logger.warning(
                        f"Gặp mã lỗi {response.status_code}. Đang chờ {backoff_wait}s trước khi retry..."
                    )
                    time.sleep(backoff_wait)
                    continue

                response.raise_for_status()
                logger.info(f"Thành công: {url} [{response.status_code}]")
                return response

            except requests.exceptions.RequestException as exc:
                logger.error(f"Lỗi kết nối tại lần thử {attempt}: {exc}")
                if attempt < self.max_retries:
                    backoff_wait = 2 ** attempt
                    time.sleep(backoff_wait)
                else:
                    logger.critical(f"Đã thử tối đa {self.max_retries} lần nhưng thất bại: {url}")
                    return None
        return None


if __name__ == "__main__":
    crawler = ResilientCrawler(rate_limit_delay=(0.5, 1.0))
    
    # Test gọi endpoint ổn định
    resp = crawler.fetch("https://httpbin.org/get")
    if resp:
        print("[✓] Kết quả test crawler:", resp.json().get("headers", {}).get("User-Agent"))
