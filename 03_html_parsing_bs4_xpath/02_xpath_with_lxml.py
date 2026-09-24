"""
Module 03: Trích Xuất Dữ Liệu Bằng XPath Với lxml
Nội dung:
1. Cú pháp XPath cơ bản (//, @, contains, text()).
2. Điều hướng tương đối (cha / con / anh em).
3. Sử dụng thư viện lxml.html để truy vấn DOM siêu tốc.
"""

import sys
from lxml import html

if sys.platform.startswith("win"):
    sys.stdout.reconfigure(encoding="utf-8")

SAMPLE_HTML = """
<div id="catalog">
    <div class="category-header">
        <h2>Phụ Kiện Điện Thoại</h2>
    </div>
    <ul class="item-list">
        <li class="item" id="p-1">
            <span class="name">Củ sạc nhanh Anker 65W</span>
            <span class="brand">Anker</span>
            <span class="price-val">650000</span>
            <a href="/buy/1" class="btn-buy">Mua ngay</a>
        </li>
        <li class="item" id="p-2">
            <span class="name">Cáp sạc Type-C Baseus 100W</span>
            <span class="brand">Baseus</span>
            <span class="price-val">120000</span>
            <a href="/buy/2" class="btn-buy">Mua ngay</a>
        </li>
        <li class="item out-of-stock" id="p-3">
            <span class="name">Pin dự phòng Ugreen 20000mAh</span>
            <span class="brand">Ugreen</span>
            <span class="price-val">890000</span>
            <span class="sold-out">Hết hàng</span>
        </li>
    </ul>
</div>
"""


def demo_xpath_queries():
    # Parse chuỗi HTML thành cây lxml ElementTree
    tree = html.fromstring(SAMPLE_HTML)

    print("=" * 60)
    print("DEMO TRÍCH XUẤT DỮ LIỆU BẰNG XPATH")
    print("=" * 60)

    # 1. Lấy text của thẻ tiêu đề h2 bất kể nằm ở đâu
    # //h2/text() -> Trả về danh sách chuỗi
    h2_text = tree.xpath("//h2/text()")
    print(f"[1] Tiêu đề danh mục: {h2_text[0] if h2_text else ''}")

    # 2. Lặp qua từng phần tử item (li có class chứa 'item')
    items = tree.xpath("//ul[@class='item-list']/li[contains(@class, 'item')]")
    print(f"\n[2] Tìm thấy {len(items)} sản phẩm:")

    for el in items:
        # LƯU Ý QUAN TRỌNG VỀ XPATH TƯƠNG ĐỐI:
        # Khi tìm bên trong một element cha, BẮT BUỘC phải có dấu chấm ở đầu (ví dụ: .//span)
        # Nếu viết //span thì XPath sẽ nhảy ngược ra tìm từ gốc toàn trang!
        name = el.xpath(".//span[@class='name']/text()")
        brand = el.xpath(".//span[@class='brand']/text()")
        price = el.xpath(".//span[@class='price-val']/text()")
        
        # Kiểm tra nút mua hàng hoặc nhãn hết hàng
        buy_link = el.xpath(".//a[contains(@class, 'btn-buy')]/@href")
        sold_out = el.xpath(".//span[@class='sold-out']/text()")

        name_val = name[0].strip() if name else "N/A"
        brand_val = brand[0].strip() if brand else "N/A"
        price_val = price[0].strip() if price else "0"
        status = "Còn hàng" if buy_link else (sold_out[0].strip() if sold_out else "N/A")

        print(f"  - [{brand_val}] {name_val} | Giá: {int(price_val):,} VNĐ | Trạng thái: {status}")

    # 3. Demo tìm kiếm nâng cao: Tìm sản phẩm dựa theo nội dung Text chứa chữ 'Anker'
    print("\n[3] Tìm phần tử cha chứa brand 'Anker' và lấy giá:")
    anker_price = tree.xpath("//li[contains(@class, 'item') and .//span[text()='Anker']]//span[@class='price-val']/text()")
    print(f"  -> Giá củ sạc Anker: {anker_price[0] if anker_price else 'N/A'}")


if __name__ == "__main__":
    demo_xpath_queries()
