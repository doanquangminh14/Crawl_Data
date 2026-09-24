# Module 03: Phân Tích & Bóc Tách HTML (BeautifulSoup4 & XPath với lxml)

## 📖 1. Tổng Quan Về DOM và HTML Parsing
Khi một website trả về nội dung HTML tĩnh (Server-side rendered), ta tải mã HTML về và sử dụng các công cụ bóc tách để trích xuất thông tin:

```
[ HTML String ] ---> [ Parser: lxml / html.parser ] ---> [ DOM Tree Object ] ---> [ CSS Selector / XPath Query ] ---> [ Text / Attributes ]
```

Có 2 phương pháp phổ biến và mạnh mẽ nhất để truy vấn phần tử trong DOM:
1. **CSS Selectors** (Dễ dùng, trực quan, hỗ trợ tốt trong `BeautifulSoup4`).
2. **XPath** (Cực kỳ mạnh mẽ, hỗ trợ điều hướng cha-con-anh-em và tìm kiếm theo nội dung text, hỗ trợ trong `lxml` và `parsel`).

---

## 🎯 Bảng So Sánh & Cheatsheet: CSS Selectors vs XPath

| Mục Đích Tìm Kiếm | CSS Selector | XPath |
| :--- | :--- | :--- |
| **Tìm theo thẻ (Tag)** | `div`, `p`, `h1` | `//div`, `//p`, `//h1` |
| **Tìm theo ID** | `#main-content` | `//*[@id="main-content"]` |
| **Tìm theo Class** | `.product-item` | `//*[contains(@class, "product-item")]` |
| **Tìm theo Thuộc tính (Attribute)** | `a[href]`, `input[type="text"]` | `//a[@href]`, `//input[@type="text"]` |
| **Tìm thẻ con trực tiếp** | `div > span` | `//div/span` |
| **Tìm thẻ con bất kỳ cấp độ** | `div span` | `//div//span` |
| **Lấy thuộc tính (Attributes)** | `tag.get('href')` | `//a/@href` |
| **Lấy nội dung chữ (Text)** | `tag.get_text()` | `//div/text()` hoặc `//div//text()` |
| **Tìm theo nội dung chữ (Text match)** | ❌ *Không hỗ trợ trực tiếp* | `//button[contains(text(), "Mua ngay")]` |
| **Đi ngược lên thẻ cha (Parent)** | ❌ *Không hỗ trợ trực tiếp* | `//span/parent::div` hoặc `//span/..` |

---

## 💻 Các Bài Thực Hành Trong Module

1. **`01_bs4_basics.py`**:
   - Sử dụng `BeautifulSoup` với parser tốc độ cao `lxml`.
   - Các phương thức cốt lõi: `.find()`, `.find_all()`, `.select()`, `.select_one()`.
   - Lấy Text sạch (`.get_text(strip=True)`), lấy attributes (`tag.get('href')`, `tag['src']`).

2. **`02_xpath_with_lxml.py`**:
   - Sử dụng `lxml.html` để truy vấn cấu trúc DOM bằng biểu thức XPath.
   - Kỹ thuật điều hướng đa chiều: tìm kiếm theo text, tìm thẻ cha (`/..`), tìm thẻ anh em (`following-sibling`).

3. **`03_table_and_list_crawler.py`**:
   - Bài toán thực chiến: Crawl bảng dữ liệu HTML Table (`<table> <tr> <td>`) và danh sách thẻ sản phẩm (Product Cards) thành danh sách dictionary có cấu trúc hoàn chỉnh.

---

## 🎯 Cách Chạy Code
```bash
python 03_html_parsing_bs4_xpath/01_bs4_basics.py
python 03_html_parsing_bs4_xpath/02_xpath_with_lxml.py
python 03_html_parsing_bs4_xpath/03_table_and_list_crawler.py
```
