"""
Module 03: BeautifulSoup4 Cơ Bản và Nâng Cao
Nội dung:
1. Parse chuỗi HTML với BeautifulSoup (dùng parser lxml).
2. Phân biệt find/find_all vs select/select_one (CSS Selectors).
3. Trích xuất Text, Clean khoảng trắng và lấy Thuộc tính (Attributes).
"""

import sys
from bs4 import BeautifulSoup

# Hỗ trợ hiển thị tiếng Việt UTF-8 chuẩn trên terminal Windows
if sys.platform.startswith("win"):
    sys.stdout.reconfigure(encoding="utf-8")

# Đoạn mã HTML mẫu giả lập trang danh sách sản phẩm
SAMPLE_HTML = """
<!DOCTYPE html>
<html lang="vi">
<head>
    <title>Cửa Hàng Công Nghệ</title>
</head>
<body>
    <div id="main-container">
        <h1 class="page-title">Danh Sách Laptop Khuyến Mãi</h1>
        <div class="product-grid">
            <article class="product-card featured" data-id="101">
                <h2 class="title"><a href="/product/macbook-m3">MacBook Air M3 (2024)</a></h2>
                <div class="price-box">
                    <span class="price original">28.990.000₫</span>
                    <span class="price sale">25.490.000₫</span>
                </div>
                <div class="specs">
                    <span class="badge">Apple M3</span>
                    <span class="badge">16GB RAM</span>
                    <span class="badge">512GB SSD</span>
                </div>
                <img src="https://example.com/images/macbook.jpg" alt="MacBook M3" class="thumbnail" />
            </article>

            <article class="product-card" data-id="102">
                <h2 class="title"><a href="/product/thinkpad-x1">ThinkPad X1 Carbon Gen 11</a></h2>
                <div class="price-box">
                    <span class="price sale">32.000.000₫</span>
                </div>
                <div class="specs">
                    <span class="badge">Intel i7 1365U</span>
                    <span class="badge">32GB RAM</span>
                </div>
                <img src="https://example.com/images/thinkpad.jpg" alt="ThinkPad X1" class="thumbnail" />
            </article>
        </div>
    </div>
</body>
</html>
"""


def demo_bs4_methods():
    # Khởi tạo đối tượng BeautifulSoup với parser 'lxml' (nhanh và chuẩn nhất)
    soup = BeautifulSoup(SAMPLE_HTML, "lxml")

    print("=" * 60)
    print("1. TÌM KIẾM BẰNG PHƯƠNG THỨC FIND & FIND_ALL")
    print("=" * 60)
    
    # Lấy thẻ h1 đầu tiên
    h1 = soup.find("h1", class_="page-title")
    if h1:
        print(f"[+] Tiêu đề trang: {h1.get_text(strip=True)}")

    # Lấy tất cả thẻ article có class là product-card
    cards = soup.find_all("article", class_="product-card")
    print(f"[+] Tìm thấy {len(cards)} thẻ sản phẩm.")

    print("\n" + "=" * 60)
    print("2. TÌM KIẾM BẰNG CSS SELECTOR (SELECT & SELECT_ONE)")
    print("=" * 60)

    # CSS Selector linh hoạt và ngắn gọn hơn rất nhiều:
    product_items = soup.select("div.product-grid > article.product-card")
    
    for idx, item in enumerate(product_items, start=1):
        # select_one trả về 1 element đầu tiên khớp điều kiện hoặc None
        title_el = item.select_one("h2.title > a")
        price_el = item.select_one(".price.sale")
        img_el = item.select_one("img.thumbnail")
        specs_els = item.select(".specs .badge")

        # Lấy thuộc tính an toàn với .get()
        product_id = item.get("data-id")
        product_url = title_el.get("href") if title_el else "N/A"
        img_src = img_el.get("src") if img_el else "N/A"
        
        # Trích xuất text và làm sạch khoảng trắng thừa
        product_title = title_el.get_text(strip=True) if title_el else "Không tên"
        price_text = price_el.get_text(strip=True) if price_el else "Liên hệ"
        specs = [badge.get_text(strip=True) for badge in specs_els]

        print(f"\n[Sản phẩm {idx}] (ID: {product_id})")
        print(f"  - Tên: {product_title}")
        print(f"  - Giá: {price_text}")
        print(f"  - Cấu hình: {', '.join(specs)}")
        print(f"  - Link: {product_url}")
        print(f"  - Ảnh: {img_src}")


if __name__ == "__main__":
    demo_bs4_methods()
