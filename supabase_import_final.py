# -*- coding: utf-8 -*-
"""
KitobBor — Supabase Import (Final, UTF-8 forced)
"""
import csv
import json
import requests
import sys
import os
from pathlib import Path
from dotenv import load_dotenv

# Force UTF-8
sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
CSV_FILE = Path("processed_books/all_books_fixed.csv")

API_URL = f"{SUPABASE_URL}/rest/v1"
HEADERS = {
    "apikey": SUPABASE_KEY,
    "Authorization": f"Bearer {SUPABASE_KEY}",
    "Content-Type": "application/json; charset=utf-8",
    "Prefer": "return=minimal"
}


def clean_text(text):
    """Matndan muammo belgilarni olib tashlash"""
    if not text:
        return ""
    text = str(text)
    # Muammo belgilar
    text = text.replace('\u2190', '')  # ←
    text = text.replace('\u2192', '')  # →
    text = text.replace('\u2191', '')  # ↑
    text = text.replace('\u2193', '')  # ↓
    text = text.replace('\u2022', '')  # •
    text = text.replace('\u2013', '-')  # –
    text = text.replace('\u2014', '-')  # —
    text = text.replace('\u2018', "'")  # '
    text = text.replace('\u2019', "'")  # '
    text = text.replace('\u201c', '"')  # "
    text = text.replace('\u201d', '"')  # "
    return text.strip()


def delete_from_table(table_name):
    url = f"{API_URL}/{table_name}"
    try:
        response = requests.delete(url, headers=HEADERS)
        if response.status_code in [200, 204]:
            print(f"  [OK] {table_name} tozalandi")
            return True
        else:
            print(f"  [WARN] {table_name}: {response.status_code}")
            return False
    except Exception as e:
        print(f"  [ERROR] {table_name}: {e}")
        return False


def insert_books(books):
    url = f"{API_URL}/books"
    success = 0
    failed = 0
    batch_size = 50

    print(f"\n[IMPORT] {len(books)} ta kitob import qilinmoqda...")

    for i in range(0, len(books), batch_size):
        batch = books[i:i + batch_size]

        try:
            # JSON'ni aniq UTF-8 bilan kodlash
            json_data = json.dumps(batch, ensure_ascii=False).encode('utf-8')

            response = requests.post(
                url,
                headers=HEADERS,
                data=json_data,
                timeout=30
            )

            if response.status_code in [200, 201, 204]:
                success += len(batch)
                print(f"  [OK] {i + len(batch)}/{len(books)}")
            else:
                print(f"  [ERROR] qator {i}: {response.status_code}")
                print(f"         {response.text[:200]}")
                failed += len(batch)
        except Exception as e:
            print(f"  [ERROR] qator {i}: {e}")
            failed += len(batch)

    print(f"\n[RESULT]")
    print(f"  Muvaffaqiyatli: {success}")
    print(f"  Xato: {failed}")
    return success, failed


def main():
    print("=" * 60)
    print("KitobBor — Supabase Import (Final)")
    print("=" * 60)

    if not SUPABASE_URL or not SUPABASE_KEY:
        print("[ERROR] .env faylda ma'lumot topilmadi!")
        return

    print(f"URL: {SUPABASE_URL}")

    if not CSV_FILE.exists():
        print(f"[ERROR] {CSV_FILE} topilmadi!")
        return

    # CSV faylni o'qish va tozalash
    books = []
    with open(CSV_FILE, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            book = {
                "title": clean_text(row["title"]),
                "author": clean_text(row["author"]),
                "category": clean_text(row["category"]),
                "barcode": clean_text(row["barcode"]),
                "location": clean_text(row["location"]),
                "available": True,
                "inventory_number": clean_text(row["inventory"]),
                "pages": int(row["pages"]) if row["pages"].isdigit() else 0,
                "price": float(row["price"]) if row["price"] else 0,
                "year": clean_text(row.get("year", "")),
                "publisher": clean_text(row.get("publisher", "")),
                "isbn": clean_text(row.get("isbn", "")),
                "copies": int(row["copies"]) if row.get("copies", "1").isdigit() else 1
            }
            # Bo'sh kitoblarni o'tkazib yuborish
            if book["title"] and len(book["title"]) > 5:
                books.append(book)

    print(f"[INFO] {len(books)} ta kitob yuklandi (tozalangan)")

    # Eski ma'lumotlarni o'chirish
    print("\n[CLEAN] Eski ma'lumotlarni o'chirish...")
    for table in ["loans", "reservations", "queue", "audit_log", "books"]:
        delete_from_table(table)

    # Import
    success, failed = insert_books(books)

    print("\n" + "=" * 60)
    if failed == 0:
        print("IMPORT MUVAFFAQIYATLI!")
    else:
        print(f"IMPORT TUGADI ({failed} xato)")
    print("=" * 60)


if __name__ == "__main__":
    main()
