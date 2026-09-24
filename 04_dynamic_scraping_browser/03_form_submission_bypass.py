"""
Module 04: Điền Form Tự Động, Xử Lý Đăng Nhập & Popup
Nội dung:
1. Thao tác tương tác người dùng: fill (gõ phím), click (bấm chuột), check (chọn ô).
2. Xử lý kịch bản đăng nhập tự động để lấy dữ liệu sau bảo vệ.
3. Kỹ thuật an toàn bắt và đóng popup nếu xuất hiện.
"""

import sys
from playwright.sync_api import sync_playwright

if sys.platform.startswith("win"):
    sys.stdout.reconfigure(encoding="utf-8")


def demo_login_and_crawl():
    """
    Thực hiện đăng nhập tự động vào: http://quotes.toscrape.com/login
    Sau đó kiểm tra giao diện sau khi đăng nhập thành công.
    """
    print("=" * 60)
    print("DEMO PLAYWRIGHT: ĐĂNG NHẬP & XỬ LÝ FORM TỰ ĐỘNG")
    print("=" * 60)

    with sync_playwright() as p:
        # Có thể đổi headless=False để tận mắt nhìn thấy trình duyệt gõ phím & bấm nút
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        print("[1] Mở trang đăng nhập...")
        page.goto("http://quotes.toscrape.com/login")

        # Điền thông tin vào form (Username / Password)
        print("[2] Nhập thông tin tài khoản...")
        page.fill('input[name="username"]', "admin_tester")
        page.fill('input[name="password"]', "password123")

        # Bấm nút Đăng nhập (Submit)
        print("[3] Bấm nút Login...")
        page.click('input[type="submit"]')

        # Chờ trang chuyển hướng xong (xuất hiện nút Logout)
        page.wait_for_selector('a[href="/logout"]', timeout=10000)

        logout_btn = page.query_selector('a[href="/logout"]')
        if logout_btn:
            print("[✓] ĐĂNG NHẬP THÀNH CÔNG! Trình duyệt đã chuyển sang trạng thái đã đăng nhập.")

        # Xử lý đóng Popup giả lập (nếu có popup modal trên các trang TMĐT)
        try:
            popup_close_btn = page.query_selector(".modal-close-btn, .btn-close-popup")
            if popup_close_btn and popup_close_btn.is_visible():
                print("[!] Phát hiện popup quảng cáo, đang tự động đóng...")
                popup_close_btn.click()
        except Exception:
            pass

        browser.close()


if __name__ == "__main__":
    demo_login_and_crawl()
