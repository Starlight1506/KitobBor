"""
Tuzatilgan CSV dan final SQL generatsiya
"""
import csv
from datetime import datetime

with open("book_copies_fixed.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    copies = list(reader)

print(f"📊 {len(copies)} ta nusxa SQL ga aylantirilmoqda...")

sql_file = "final_import.sql"
with open(sql_file, "w", encoding="utf-8") as f:
    f.write("-- KitobBor: Final Import (Tuzatilgan)\n")
    f.write(f"-- Yaratilgan: {datetime.now().isoformat()}\n")
    f.write(f"-- Jami nusxalar: {len(copies)}\n\n")
    f.write("BEGIN;\n\n")
    
    # Avval books jadvalidagi eski ma'lumotlarni tozalash (ixtiyoriy)
    f.write("-- Eski test ma'lumotlarini o'chirish\n")
    f.write("DELETE FROM books WHERE barcode LIKE '978994300%';\n\n")
    
    for c in copies:
        title = c["title"].replace("'", "''")
        author = c["author"].replace("'", "''") if c["author"] else "Noma'lum"
        category = c["category"].replace("'", "''")
        barcode = c["barcode"]
        inventory = c["inventory_number"].replace("'", "''")
        location = c["location"].replace("'", "''")
        
        f.write(f"INSERT INTO books (title, author, category, barcode, location, available, inventory_number) VALUES (\n")
        f.write(f"  '{title}',\n")
        f.write(f"  '{author}',\n")
        f.write(f"  '{category}',\n")
        f.write(f"  '{barcode}',\n")
        f.write(f"  '{location}',\n")
        f.write(f"  TRUE,\n")
        f.write(f"  '{inventory}'\n")
        f.write(f") ON CONFLICT (barcode) DO NOTHING;\n\n")
    
    f.write("COMMIT;\n")

print(f"💾 {sql_file} saqlandi")
print(f"\n📋 Statistika:")

# Guruhlash
from collections import Counter
categories = Counter(c["category"] for c in copies)
print("\n📚 Kategoriyalar bo'yicha:")
for cat, count in categories.most_common():
    print(f"  • {cat}: {count} ta nusxa")

# Noyob kitoblar
unique_books = set((c["title"], c["author"]) for c in copies)
print(f"\n🎯 Jami noyob kitoblar: {len(unique_books)}")
print(f"📦 Jami nusxalar: {len(copies)}")
