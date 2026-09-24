"""
Module 06: Lưu Trữ & Quản Lý Dữ Liệu Crawl Trong Cơ Sở Dữ Liệu SQLite
Nội dung:
1. Tạo Database và Bảng dữ liệu với rằng buộc UNIQUE để chống trùng lặp.
2. Thao tác lưu trữ dạng UPSERT (INSERT OR REPLACE / ON CONFLICT).
3. Truy vấn thống kê dữ liệu đã lưu.
"""

import sys
import sqlite3
import os
from typing import List, Dict, Any

if sys.platform.startswith("win"):
    sys.stdout.reconfigure(encoding="utf-8")


class SQLiteStorage:
    def __init__(self, db_path: str = "data/scraped_database.sqlite"):
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        self.db_path = db_path
        self._init_table()

    def _get_connection(self):
        return sqlite3.connect(self.db_path)

    def _init_table(self):
        """Khởi tạo bảng lưu trữ nếu chưa tồn tại."""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS articles (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    article_id TEXT UNIQUE,
                    title TEXT NOT NULL,
                    url TEXT,
                    author TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            conn.commit()

    def save_articles(self, articles: List[Dict[str, Any]]) -> int:
        """
        Lưu danh sách bài viết vào SQLite.
        Sử dụng 'INSERT OR IGNORE' để bỏ qua bản ghi nếu article_id đã tồn tại.
        """
        query = """
            INSERT OR IGNORE INTO articles (article_id, title, url, author)
            VALUES (?, ?, ?, ?)
        """
        data_tuples = [
            (
                item.get("article_id"),
                item.get("title"),
                item.get("url"),
                item.get("author")
            )
            for item in articles
        ]

        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.executemany(query, data_tuples)
            inserted_count = cursor.rowcount
            conn.commit()

        return inserted_count

    def fetch_all(self):
        """Lấy toàn bộ dữ liệu ra để xem."""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT article_id, title, author, created_at FROM articles")
            return cursor.fetchall()


if __name__ == "__main__":
    print("=" * 60)
    print("DEMO LƯU TRỮ VÀO SQLITE DATABASE")
    print("=" * 60)

    db = SQLiteStorage()

    sample_articles = [
        {"article_id": "art_101", "title": "Hướng dẫn Web Scraping cơ bản", "url": "https://example.com/art1", "author": "Minh Doan"},
        {"article_id": "art_102", "title": "Tối ưu hiệu năng Python với Asyncio", "url": "https://example.com/art2", "author": "Alex Nguyen"},
        {"article_id": "art_101", "title": "Bị trùng ID 101", "url": "https://example.com/art1_dup", "author": "Unknown"}
    ]

    print("[1] Tiến hành lưu danh sách bài viết vào Database...")
    inserted = db.save_articles(sample_articles)
    print(f"[✓] Đã chèn mới: {inserted} bản ghi (các bản ghi trùng ID đã tự động bị bỏ qua).")

    print("\n[2] Dữ liệu hiện có trong Database:")
    rows = db.fetch_all()
    for r in rows:
        print(f"  - [{r[0]}] {r[1]} (Tác giả: {r[2]}) - Lưu lúc: {r[3]}")
