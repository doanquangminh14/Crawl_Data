"""
Module 04: Xử Lý Cuộn Trang Vô Tận (Infinite Scroll)
Nội dung:
1. Kỹ thuật cuộn trang từng bước (step-by-step scrolling).
2. So sánh chiều cao trang (scrollHeight) để dừng khi tải hết bài viết.
"""

import sys
import time
from playwright.sync_api import sync_playwright

if sys.platform.startswith("win"):
    sys.stdout.reconfigure(encoding="utf-8")


def crawl_infinite_scroll(max_scroll_times: int = 5):
    """
    Crawl trang có cơ chế cuộn trang vô tận: http://quotes.toscrape.com/scroll
    """
    print("=" * 60)
    print("DEMO PLAYWRIGHT: XỬ LÝ INFINITE SCROLL (CUỘN TRANG VÔ TẬN)")
    print("=" * 60)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        print("[+] Đang mở trang web...")
        page.goto("http://quotes.toscrape.com/scroll", timeout=30000)
        page.wait_for_selector(".quote")

        scroll_count = 0
        last_height = page.evaluate("() => document.body.scrollHeight")

        while scroll_count < max_scroll_times:
            scroll_count += 1
            print(f"[+] Lần cuộn thứ {scroll_count}/{max_scroll_times}...")

            # Thực thi JavaScript cuộn xuống đáy trang
            page.evaluate("() => window.scrollTo(0, document.body.scrollHeight)")

            # Chờ 1.5s để server phản hồi và DOM render thêm dữ liệu mới
            time.sleep(1.5)

            # Tính lại chiều cao mới của trang web
            new_height = page.evaluate("() => document.body.scrollHeight")
            
            # Đếm số lượng item hiện có trên trang
            current_items_count = len(page.query_selector_all(".quote"))
            print(f"    -> Đã load được tổng cộng: {current_items_count} items")

            # Nếu chiều cao không đổi sau khi cuộn -> Đã hết dữ liệu
            if new_height == last_height:
                print("[!] Chiều cao trang không tăng -> Đã chạm đáy trang web!")
                break

            last_height = new_height

        print(f"\n[✓] Kết thúc quá trình cuộn. Thu thập tổng cộng {len(page.query_selector_all('.quote'))} quotes.")
        browser.close()


if __name__ == "__main__":
    crawl_infinite_scroll(max_scroll_times=3)
