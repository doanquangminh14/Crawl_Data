"""
Module 06: Làm Sạch, Khử Trùng Lặp và Xuất Dữ Liệu Ra JSON / CSV
Nội dung:
1. Chuẩn hóa dữ liệu thô (Price parse sang int/float, text strip).
2. Khử trùng lặp dựa trên ID hoặc URL duy nhất.
3. Xuất ra định dạng JSON UTF-8 và CSV (Pandas).
"""

import sys
import json
import re
import os
import pandas as pd
from typing import List, Dict, Any

if sys.platform.startswith("win"):
    sys.stdout.reconfigure(encoding="utf-8")

# Dữ liệu cào thô giả lập có nhiều lỗi và trùng lặp
RAW_CRAWLED_DATA = [
    {"id": "sp_01", "name": "  Bàn phím cơ AKKO 3087  \n", "price_raw": " 1.250.000 ₫ ", "category": "Gaming"},
    {"id": "sp_02", "name": "Chuột Logitech G102 Lightsync", "price_raw": "399.000 VNĐ", "category": "Gaming"},
    # Bị trùng id với sp_01
    {"id": "sp_01", "name": "Bàn phím cơ AKKO 3087", "price_raw": "1.250.000 đ", "category": "Gaming"},
    {"id": "sp_03", "name": "Tai nghe Sony WH-1000XM5 ", "price_raw": "6.990.000đ", "category": "Audio"},
]


def clean_price(price_str: str) -> int:
    """Chuyển đổi chuỗi giá tiền dạng '1.250.000 ₫' thành số nguyên int 1250000."""
    if not price_str:
        return 0
    # Xóa tất cả các ký tự không phải số
    digits_only = re.sub(r"[^\d]", "", price_str)
    return int(digits_only) if digits_only else 0


def clean_and_deduplicate(items: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Làm sạch từng trường và khử các bản ghi trùng lặp."""
    seen_ids = set()
    cleaned_items = []

    for item in items:
        item_id = item.get("id")
        
        # Bỏ qua nếu ID này đã từng được xử lý trước đó
        if item_id in seen_ids:
            print(f"[!] Phát hiện bản ghi trùng ID: {item_id} -> Đã bỏ qua.")
            continue
        
        seen_ids.add(item_id)

        cleaned_item = {
            "id": item_id,
            "name": item.get("name", "").strip(),
            "price": clean_price(item.get("price_raw", "")),
            "category": item.get("category", "").strip()
        }
        cleaned_items.append(cleaned_item)

    return cleaned_items


def export_data(cleaned_items: List[Dict[str, Any]]):
    """Xuất danh sách dữ liệu ra file JSON và CSV vào thư mục ./data/"""
    os.makedirs("data", exist_ok=True)

    # 1. Xuất ra file JSON
    json_path = "data/products_cleaned.json"
    with open(json_path, "w", encoding="utf-8") as f:
        # ensure_ascii=False để giữ nguyên dấu Tiếng Việt chuẩn UTF-8
        json.dump(cleaned_items, f, indent=2, ensure_ascii=False)
    print(f"[✓] Đã xuất {len(cleaned_items)} dòng ra file JSON: {json_path}")

    # 2. Xuất ra file CSV bằng Pandas
    csv_path = "data/products_cleaned.csv"
    df = pd.DataFrame(cleaned_items)
    # encoding='utf-8-sig' giúp Excel mở file tiếng Việt không bị lỗi font
    df.to_csv(csv_path, index=False, encoding="utf-8-sig")
    print(f"[✓] Đã xuất file CSV: {csv_path}")


if __name__ == "__main__":
    print("=" * 60)
    print("DEMO DATA CLEANING & EXPORT PIPELINE")
    print("=" * 60)
    
    cleaned = clean_and_deduplicate(RAW_CRAWLED_DATA)
    export_data(cleaned)
