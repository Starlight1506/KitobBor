"""
KitobBor — Supabase'ga avtomatik import (.env orqali)
554 ta kitob, 7315 nusxa
"""
import csv
from supabase import create_client, Client
from pathlib import Path
import time
from dotenv import load_dotenv
import os

# .env faylni yuklash
load_dotenv()

# Supabase sozlamalari
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

# CSV fayl yo'li
CSV_FILE = Path("processed_books/all_books_fixed.csv")


def clear_existing_data(supabase: Client):
    """Eski ma'lumotlarni o'chirish"""
    print("\n🗑️ Eski ma'lumotlarni o'chirish...")

    tables = ["loans", "reservations", "queue", "audit_log", "books"]
    for table in tables:
        try:
            supabase.table(table).delete().neq("id", 0).execute()
            print(f"  ✅ {table} tozalandi")
        except Exception as e:
            print(f"  ⚠️ {table}: {e}")
    return True


def import_books(supabase: Client, books: list):
    """Kitoblarni import qilish"""
    print(f"\n📚 {len(books)} ta kitob import qilinmoqda...")

    success = 0
    failed = 0
    batch_size = 50

    for i in range(0, len(books), batch_size):
        batch = books[i:i + batch_size]

        try:
            supabase.table("books").insert(batch).execute()
            success += len(batch)
            print(f"  ✅ {i + len(batch)}/{len(books)} ta kitob qo'shildi")
        except Exception as e:
            print(f"  ❌ Xatolik (qator {i}): {e}")
            failed += len(batch)

        time.sleep(0.5)

    print(f"\n📊 Natija:")
    print(f"  ✅ Muvaffaqiyatli: {success}")
    print(f"  ❌ Xato: {failed}")


def main():
    """Asosiy funksiya"""
    print("=" * 60)
    print("🚀 KitobBor — Supabase Import")
    print("=" * 60)

    # Supabase ma'lumotlarini tekshirish
    if not SUPABASE_URL or not SUPABASE_KEY:
        print("❌ .env faylda SUPABASE_URL yoki SUPABASE_KEY topilmadi!")
        print("   .env faylini yarating va to'g'ri ma'lumotlarni qo'shing")
        return

    print(f"📡 Supabase URL: {SUPABASE_URL}")

    # Supabase client yaratish
    supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
    print("✅ Supabase'ga ulandi")

    # CSV faylni tekshirish
    if not CSV_FILE.exists():
        print(f"❌ {CSV_FILE} topilmadi!")
        return

    # CSV faylni o'qish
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

    print(f"📖 {len(books)} ta kitob yuklandi")

    # Eski ma'lumotlarni o'chirish
    if not clear_existing_data(supabase):
        print("❌ Eski ma'lumotlarni o'chirib bo'lmadi!")
        return

    # Yangi kitoblarni import qilish
    import_books(supabase, books)

    print("\n" + "=" * 60)
    print("🎉 Import tugadi!")
    print("=" * 60)


if __name__ == "__main__":
    main()
