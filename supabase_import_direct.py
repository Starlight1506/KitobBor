"""
KitobBor — Supabase Import (Direct HTTP, no SDK)
"""
import csv
import json
import requests
from pathlib import Path
from dotenv import load_dotenv
import os
import time

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
CSV_FILE = Path("processed_books/all_books_fixed.csv")

# Supabase REST API endpoint
API_URL = f"{SUPABASE_URL}/rest/v1"
HEADERS = {
    "apikey": SUPABASE_KEY,
    "Authorization": f"Bearer {SUPABASE_KEY}",
    "Content-Type": "application/json",
    "Prefer": "return=minimal"
}


def delete_from_table(table_name):
    """Jadvaldan barcha ma'lumotlarni o'chirish"""
    url = f"{API_URL}/{table_name}"
    try:
        response = requests.delete(url, headers=HEADERS)
        if response.status_code in [200, 204]:
            print(f"  [OK] {table_name} tozalandi")
            return True
        else:
            print(f"  [WARN] {table_name}: {response.status_code} - {response.text[:100]}")
            return False
    except Exception as e:
        print(f"  [ERROR] {table_name}: {e}")
        return False


def insert_books(books):
    """Kitoblarni qo'shish"""
    url = f"{API_URL}/books"
    
    success = 0
    failed = 0
    batch_size = 50
    
    print(f"\n[IMPORT] {len(books)} ta kitob import qilinmoqda...")
    
    for i in range(0, len(books), batch_size):
        batch = books[i:i + batch_size]
        
        try:
            response = requests.post(url, headers=HEADERS, json=batch)
            
            if response.status_code in [200, 201, 204]:
                success += len(batch)
                print(f"  [OK] {i + len(batch)}/{len(books)} ta kitob qo'shildi")
            else:
                print(f"  [ERROR] qator {i}: {response.status_code}")
                print(f"         {response.text[:200]}")
                failed += len(batch)
        except Exception as e:
            print(f"  [ERROR] qator {i}: {e}")
            failed += len(batch)
        
        time.sleep(0.3)
    
    print(f"\n[RESULT]")
    print(f"  Muvaffaqiyatli: {success}")
    print(f"  Xato: {failed}")
    
    return success, failed


def main():
    print("=" * 60)
    print("KitobBor — Supabase Import (Direct HTTP)")
    print("=" * 60)
    
    if not SUPABASE_URL or not SUPABASE_KEY:
        print("[ERROR] .env faylda SUPABASE_URL yoki SUPABASE_KEY topilmadi!")
        return
    
    print(f"URL: {SUPABASE_URL}")
    
    # CSV faylni o'qish
    if not CSV_FILE.exists():
        print(f"[ERROR] {CSV_FILE} topilmadi!")
        return
    
    with open(CSV_FILE, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        books = []
        for row in reader:
            book = {
                "title": row["title"],
                "author": row["author"],
                "category": row["category"],
                "barcode": row["barcode"],
                "location": row["location"],
                "available": True,
                "inventory_number": row["inventory"],
                "pages": int(row["pages"]) if row["pages"].isdigit() else 0,
                "price": float(row["price"]) if row["price"] else 0,
                "year": row.get("year", ""),
                "publisher": row.get("publisher", ""),
                "isbn": row.get("isbn", ""),
                "copies": int(row["copies"]) if row.get("copies", "1").isdigit() else 1
            }
            books.append(book)
    
    print(f"[INFO] {len(books)} ta kitob yuklandi")
    
    # Eski ma'lumotlarni o'chirish
    print("\n[CLEAN] Eski ma'lumotlarni o'chirish...")
    tables = ["loans", "reservations", "queue", "audit_log", "books"]
    for table in tables:
        delete_from_table(table)
    
    # Yangi kitoblarni import qilish
    success, failed = insert_books(books)
    
    print("\n" + "=" * 60)
    if failed == 0:
        print("IMPORT MUVAFFAQIYATLI TUGADI!")
    else:
        print(f"IMPORT TUGADI (xatolar bilan: {failed})")
    print("=" * 60)


if __name__ == "__main__":
    main()
