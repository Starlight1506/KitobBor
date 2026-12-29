"""
KitobBor — Supabase Import (Emoji-free version)
"""
import csv
from supabase import create_client, Client
from pathlib import Path
import time
from dotenv import load_dotenv
import os

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
CSV_FILE = Path("processed_books/all_books_fixed.csv")


def clear_existing_data(supabase: Client):
    print("\n[CLEAN] Eski ma'lumotlarni o'chirish...")
    tables = ["loans", "reservations", "queue", "audit_log", "books"]
    for table in tables:
        try:
            supabase.table(table).delete().neq("id", 0).execute()
            print(f"  [OK] {table} tozalandi")
        except Exception as e:
            print(f"  [WARN] {table}: {e}")
    return True


def import_books(supabase: Client, books: list):
    print(f"\n[IMPORT] {len(books)} ta kitob import qilinmoqda...")
    success = 0
    failed = 0
    batch_size = 50

    for i in range(0, len(books), batch_size):
        batch = books[i:i + batch_size]
        try:
            supabase.table("books").insert(batch).execute()
            success += len(batch)
            print(f"  [OK] {i + len(batch)}/{len(books)} ta kitob qo'shildi")
        except Exception as e:
            print(f"  [ERROR] qator {i}: {e}")
            failed += len(batch)
        time.sleep(0.5)

    print(f"\n[RESULT]")
    print(f"  Muvaffaqiyatli: {success}")
    print(f"  Xato: {failed}")


def main():
    print("=" * 60)
    print("KitobBor — Supabase Import")
    print("=" * 60)

    if not SUPABASE_URL or not SUPABASE_KEY:
        print("[ERROR] .env faylda SUPABASE_URL yoki SUPABASE_KEY topilmadi!")
        return

    print(f"URL: {SUPABASE_URL}")
    supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
    print("[OK] Supabase'ga ulandi")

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

    if not clear_existing_data(supabase):
        print("[ERROR] Eski ma'lumotlarni o'chirib bo'lmadi!")
        return

    import_books(supabase, books)

    print("\n" + "=" * 60)
    print("IMPORT TUGADI!")
    print("=" * 60)


if __name__ == "__main__":
    main()
