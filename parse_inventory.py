"""
KitobBor — Inventar ro'yxatini tahlil qilish
Har bir nusxa alohida yozuv sifatida bazaga qo'shiladi
"""
import openpyxl
import csv
import re
from datetime import datetime

def generate_ean13(prefix="978", country="9943", publisher="00", book_id=1):
    """EAN-13 shtrix-kod generatsiya"""
    book_str = str(book_id).zfill(4)[-4:]
    base = f"{prefix}{country}{publisher}{book_str}"
    checksum = 0
    for i, digit in enumerate(base):
        weight = 1 if i % 2 == 0 else 3
        checksum += int(digit) * weight
    checksum = (10 - (checksum % 10)) % 10
    return base + str(checksum)

def split_author_title(text):
    """Muallif va sarlavhani ajratish"""
    if not text:
        return "", ""
    
    text = str(text).strip()
    
    # Pattern 1: "LastName, FirstName. Title..."
    match = re.match(r'^([A-Z][a-z]+,\s+[A-Z][a-z]+(?:\s+[A-Z][a-z]+)?)\.\s+(.+)$', text)
    if match:
        return match.group(1).strip(), match.group(2).strip()
    
    # Pattern 2: "LastName FirstName. Title..."
    match = re.match(r'^([A-Z][a-z]+\s+[A-Z][a-z]+(?:\s+[A-Z][a-z]+)?)\.\s+(.+)$', text)
    if match:
        return match.group(1).strip(), match.group(2).strip()
    
    # Pattern 3: Multiple authors
    match = re.match(r'^((?:[A-Z][a-z]+(?:\s+[A-Z][a-z]+)?,\s*)+(?:[A-Z][a-z]+(?:\s+[A-Z][a-z]+)?)?)\.\s+(.+)$', text)
    if match:
        return match.group(1).strip(), match.group(2).strip()
    
    # Pattern 4: First part before period
    parts = text.split('.', 1)
    if len(parts) == 2 and len(parts[0].strip()) < 80:
        return parts[0].strip(), parts[1].strip()
    
    return "", text

def detect_category(title, author):
    """Kategoriyani aniqlash"""
    text = (title + " " + author).lower()
    
    categories = {
        "Axborot texnologiyalari": ["python", "java", "dasturlash", "algoritm", "web", "kiber", "tarmoq", "security", "engineering", "distributed", "systems", "database", "sql", "programming", "code", "software", "data structures", "algorithms"],
        "Matematika": ["matematika", "algebra", "geometriya", "analiz", "statistika", "calculus", "mathematics"],
        "Fizika": ["fizika", "physics", "quantum", "mechanics", "thermodynamics"],
        "Kimyo": ["kimyo", "chemistry", "organic", "inorganic"],
        "Biologiya": ["biologiya", "biology", "genetics", "ecology"],
        "Jahon iqtisodiyoti": ["iqtisodiyot", "economics", "finance", "business", "management"],
        "Huquqshunoslik": ["huquq", "law", "legal", "constitution"],
        "Pedagogika": ["pedagogika", "education", "teaching", "learning"],
        "Ona tili va adabiyot": ["adabiyot", "literature", "tilshunoslik"],
        "Ingliz tili": ["ingliz", "english", "ielts", "toefl", "language"],
        "Tarix": ["tarix", "history", "temur", "bobur"],
        "Falsafa": ["falsafa", "philosophy", "ethics", "logic"],
        "Badiiy adabiyot": ["roman", "novel", "fiction", "hikoya", "qissa"]
    }
    
    for category, keywords in categories.items():
        for kw in keywords:
            if kw in text:
                return category
    
    return "Badiiy adabiyot"

def parse_inventory(input_file):
    print(f"📂 {input_file} o'qilmoqda...")
    wb = openpyxl.load_workbook(input_file, data_only=True)
    ws = wb.active
    
    print(f"📊 Jami qatorlar: {ws.max_row}")
    
    # Har bir nusxa alohida yozuv
    copies = []
    copy_id = 1
    
    # Qator 10 dan boshlab
    for row_idx in range(10, ws.max_row + 1):
        row = list(ws.iter_rows(min_row=row_idx, max_row=row_idx, values_only=True))[0]
        
        if not any(row) or not row[0]:
            continue
        
        # D ustuni: Muallif va sarlavha
        author_title = row[3] if len(row) > 3 else ""
        if not author_title:
            continue
        
        author, title = split_author_title(str(author_title))
        
        # Inventar raqami (B ustuni)
        inventory_num = row[1] if len(row) > 1 else ""
        
        # Nashr yili (E ustuni)
        year = row[4] if len(row) > 4 else ""
        
        # Kategoriya
        category = detect_category(title, author)
        
        # Barcode (har bir nusxa uchun alohida)
        barcode = generate_ean13(book_id=copy_id)
        
        # Joylashuv (inventar raqami bo'yicha)
        location = f"Zal: 1 | Javon: A | Tokcha: {copy_id}"
        
        copies.append({
            "id": copy_id,
            "title": title,
            "author": author,
            "category": category,
            "year": str(year) if year else "",
            "barcode": barcode,
            "inventory_number": str(inventory_num) if inventory_num else f"INV-{copy_id}",
            "location": location,
            "available": True  # Barcha nusxalar dastlab mavjud
        })
        
        copy_id += 1
    
    print(f"\n✅ {len(copies)} ta nusxa topildi")
    
    # Guruhlash statistikasi
    books_grouped = {}
    for copy in copies:
        key = f"{copy['author']}|||{copy['title']}"
        if key not in books_grouped:
            books_grouped[key] = {
                "title": copy["title"],
                "author": copy["author"],
                "category": copy["category"],
                "total_copies": 0,
                "available_copies": 0,
                "reserved_copies": 0
            }
        books_grouped[key]["total_copies"] += 1
        books_grouped[key]["available_copies"] += 1  # Hammasi hozircha mavjud
    
    print(f"📚 Jami noyob kitoblar: {len(books_grouped)}")
    
    return copies, books_grouped

def export_results(copies, books_grouped):
    # 1. CSV — har bir nusxa alohida
    csv_file = "book_copies.csv"
    with open(csv_file, "w", encoding="utf-8", newline="") as f:
        fieldnames = ["id", "title", "author", "category", "year", "barcode", "inventory_number", "location", "available"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for c in copies:
            writer.writerow(c)
    print(f"💾 {csv_file} saqlandi ({len(copies)} ta nusxa)")
    
    # 2. SQL — har bir nusxa alohida INSERT
    sql_file = "import_book_copies.sql"
    with open(sql_file, "w", encoding="utf-8") as f:
        f.write("-- KitobBor: Inventar ro'yxatidan import\n")
        f.write(f"-- Yaratilgan: {datetime.now().isoformat()}\n")
        f.write(f"-- Jami nusxalar: {len(copies)}\n")
        f.write(f"-- Jami noyob kitoblar: {len(books_grouped)}\n\n")
        f.write("BEGIN;\n\n")
        
        for c in copies:
            title = c["title"].replace("'", "''")
            author = c["author"].replace("'", "''") if c["author"] else "Noma'lum"
            category = c["category"].replace("'", "''")
            barcode = c["barcode"]
            inventory = c["inventory_number"].replace("'", "''")
            location = c["location"].replace("'", "''")
            
            f.write(f"-- {title[:40]}... (Inv: {inventory})\n")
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
    
    # 3. Guruhlangan statistika
    stats_file = "books_summary.csv"
    with open(stats_file, "w", encoding="utf-8", newline="") as f:
        fieldnames = ["title", "author", "category", "total_copies", "available_copies", "reserved_copies"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for key, book in books_grouped.items():
            writer.writerow(book)
    print(f"💾 {stats_file} saqlandi (guruhlangan)")
    
    # Konsolga chiqarish
    print("\n" + "="*70)
    print("📋 KITOBLAR RO'YXATI (GURUHLANGAN)")
    print("="*70)
    
    for idx, (key, book) in enumerate(books_grouped.items(), 1):
        print(f"\n{idx}. 📖 {book['title'][:60]}")
        print(f"   ✍️  Muallif: {book['author']}")
        print(f"   📚 Kategoriya: {book['category']}")
        print(f"   📊 Jami nusxalar: {book['total_copies']}")
        print(f"   ✅ Mavjud: {book['available_copies']}")
        print(f"   🔒 Bron qilingan: {book['reserved_copies']}")
    
    print("\n" + "="*70)
    print(f"📊 JAMI STATISTIKA:")
    print(f"  • Noyob kitoblar: {len(books_grouped)}")
    print(f"  • Jami nusxalar: {len(copies)}")
    print(f"  • Mavjud nusxalar: {sum(b['available_copies'] for b in books_grouped.values())}")
    print("="*70)

if __name__ == "__main__":
    import sys
    input_file = sys.argv[1] if len(sys.argv) > 1 else "kitoblar.xlsx"
    copies, books_grouped = parse_inventory(input_file)
    if copies:
        export_results(copies, books_grouped)
        print(f"\n🎯 Bajarildi!")
        print("📝 Endi Supabase SQL Editor'da import_book_copies.sql ni ishga tushiring.")
