"""
Module 03: Thu Thập Dữ Liệu Bảng HTML (Table) & Danh Sách Sách Thực Chiến
Nội dung:
1. Parse dữ liệu bảng <table>, trích xuất Header và các Hàng <tr> <td>.
2. Crawl trang web mẫu thực tế (Books to Scrape) có cấu trúc HTML chuẩn.
"""

import sys
import requests
from bs4 import BeautifulSoup
from typing import List, Dict, Any

if sys.platform.startswith("win"):
    sys.stdout.reconfigure(encoding="utf-8")


def parse_html_table(table_html: str) -> List[Dict[str, str]]:
    """Hàm tiện ích chuyển đổi bất kỳ thẻ <table> HTML nào thành danh sách Dict."""
    soup = BeautifulSoup(table_html, "lxml")
    table = soup.find("table")
    if not table:
        return []

    # 1. Trích xuất tiêu đề cột (Headers từ <th>)
    headers = [th.get_text(strip=True) for th in table.find_all("th")]

    rows_data = []
    # 2. Lặp qua các dòng trong <tbody> hoặc <tr>
    rows = table.find_all("tr")
    for row in rows:
        cells = row.find_all("td")
        if not cells:
            continue
        
        cell_values = [cell.get_text(strip=True) for cell in cells]
        
        # Ghép cặp headers với values tương ứng
        if headers and len(headers) == len(cell_values):
            row_dict = dict(zip(headers, cell_values))
        else:
            row_dict = {f"col_{i}": val for i, val in enumerate(cell_values)}
            
        rows_data.append(row_dict)

    return rows_data


def crawl_books_to_scrape(max_pages: int = 2) -> List[Dict[str, Any]]:
    """
    Crawl website luyện tập scraping nổi tiếng: http://books.toscrape.com
    Trích xuất: Tiêu đề sách, Giá bán, Tình trạng còn hàng, Đánh giá sao (Rating).
    """
    base_url = "http://books.toscrape.com/catalogue/page-{}.html"
    results = []
    
    # Bản đồ ánh xạ class sao thành số nguyên
    rating_map = {
        "One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5
    }

    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}

    print(f"[*] Bắt đầu crawl 'Books to Scrape' ({max_pages} trang)...")

    for page_num in range(1, max_pages + 1):
        url = base_url.format(page_num)
        print(f"[+] Đang cào trang {page_num}: {url}")

        try:
            resp = requests.get(url, headers=headers, timeout=10)
            if resp.status_code != 200:
                print(f"[-] Không thể tải trang {page_num} (Code: {resp.status_code})")
                break

            soup = BeautifulSoup(resp.text, "lxml")
            book_cards = soup.select("article.product_pod")

            for card in book_cards:
                title_tag = card.select_one("h3 > a")
                price_tag = card.select_one(".price_color")
                stock_tag = card.select_one(".availability")
                rating_tag = card.select_one("p.star-rating")

                # Lấy tên sách đầy đủ từ thuộc tính 'title'
                title = title_tag.get("title") if title_tag else "N/A"
                price = price_tag.get_text(strip=True) if price_tag else "0"
                in_stock = "In stock" in (stock_tag.get_text() if stock_tag else "")
                
                # Trích xuất số sao từ class ví dụ: class="star-rating Three"
                star_classes = rating_tag.get("class", []) if rating_tag else []
                stars = 0
                for c in star_classes:
                    if c in rating_map:
                        stars = rating_map[c]

                results.append({
                    "title": title,
                    "price": price,
                    "in_stock": in_stock,
                    "rating_stars": stars
                })

        except requests.exceptions.RequestException as err:
            print(f"[-] Lỗi mạng: {err}")
            break

    print(f"[✓] Đã thu thập {len(results)} cuốn sách thành công.")
    return results


if __name__ == "__main__":
    # Demo 1: Table parsing
    table_html = """
    <table>
        <thead>
            <tr><th>Tên Cổ Phiếu</th><th>Giá Khớp</th><th>Thay Đổi</th></tr>
        </thead>
        <tbody>
            <tr><td>FPT</td><td>135,000</td><td>+2.5%</td></tr>
            <tr><td>VCB</td><td>92,000</td><td>-0.5%</td></tr>
        </tbody>
    </table>
    """
    print("--- DEMO PARSE HTML TABLE ---")
    print(parse_html_table(table_html))

    # Demo 2: Crawl sách thực tế
    print("\n--- DEMO CRAWL BOOKS TO SCRAPE ---")
    books = crawl_books_to_scrape(max_pages=1)
    for b in books[:3]:
        print(f"- {b['title'][:40]}... | Giá: {b['price']} | {b['rating_stars']}★ | Còn hàng: {b['in_stock']}")
