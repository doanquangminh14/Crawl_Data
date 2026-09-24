"""
Module 04: Playwright Cơ Bản - Khởi Tạo & Bóc Tách Web Động
Nội dung:
1. Chạy Chromium với Playwright (Hỗ trợ cả chế độ hiển thị headless=False để debug).
2. Tự động chờ (Auto-wait) phần tử xuất hiện trong DOM.
3. Chụp ảnh màn hình (Screenshot) bằng chứng.
"""

import sys
from playwright.sync_api import sync_playwright

if sys.platform.startswith("win"):
    sys.stdout.reconfigure(encoding="utf-8")


def scrape_quotes_dynamic():
    """Crawl trang web có render JS: http://quotes.toscrape.com/js/"""
    print("=" * 60)
    print("DEMO PLAYWRIGHT: CÀO TRANG JAVASCRIPT ĐỘNG")
    print("=" * 60)

    with sync_playwright() as p:
        # Khởi chạy trình duyệt Chromium
        # headless=True: chạy ngầm không hiện cửa sổ; headless=False: hiện cửa sổ để quan sát
        browser = p.chromium.launch(headless=True)
        
        # Tạo ngữ cảnh duyệt web mới kèm tùy biến User-Agent & kích thước màn hình
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
            viewport={"width": 1280, "height": 800}
        )
        page = context.new_page()

        print("[+] Đang truy cập trang web render JS...")
        page.goto("http://quotes.toscrape.com/js/", timeout=30000)

        # Chờ cho đến khi class .quote xuất hiện trên màn hình
        page.wait_for_selector(".quote", timeout=10000)

        # Trích xuất tất cả các quote items
        quote_elements = page.query_selector_all(".quote")
        print(f"[+] Tìm thấy {len(quote_elements)} câu danh ngôn được sinh bởi JavaScript:\n")

        for idx, el in enumerate(quote_elements[:5], start=1):
            text_el = el.query_selector(".text")
            author_el = el.query_selector(".author")
            tag_els = el.query_selector_all(".tags .tag")

            quote_text = text_el.inner_text() if text_el else ""
            author = author_el.inner_text() if author_el else ""
            tags = [t.inner_text() for t in tag_els]

            print(f"[{idx}] {quote_text}")
            print(f"    - Tác giả: {author} | Tags: {', '.join(tags)}")

        # Lưu ảnh chụp màn hình (Screenshot) để kiểm tra kết quả
        screenshot_path = "data/playwright_quotes_preview.png"
        page.screenshot(path=screenshot_path)
        print(f"\n[✓] Đã lưu ảnh chụp màn hình vào: {screenshot_path}")

        browser.close()


if __name__ == "__main__":
    scrape_quotes_dynamic()
