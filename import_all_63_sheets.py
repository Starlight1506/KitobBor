"""
KitobBor — 63 ta listdan to'liq import
Muallif ajratish, duplikat guruhlash, ISBN barcode
"""
import openpyxl
import csv
import re
from datetime import datetime
from collections import defaultdict
from pathlib import Path

EXCEL_FILE = "/home/asadxoja/KitobBor/akt-2026.xlsx"
OUTPUT_DIR = Path("processed_books")
OUTPUT_DIR.mkdir(exist_ok=True)

def split_author_title(text):
    """Muallif va sarlavhani ajratish"""
    if not text:
        return "", ""
    
    text = str(text).strip()
    
    # Pattern 1: "LastName FirstName. Title..."
    match = re.match(r'^([A-Z][a-z]+(?:\s+[A-Z][a-z]+)+)\.\s+(.+)$', text)
    if match:
        return match.group(1).strip(), match.group(2).strip()
    
    # Pattern 2: "LastName, FirstName. Title..."
    match = re.match(r'^([A-Z][a-z]+,\s+[A-Z][a-z]+(?:\s+[A-Z][a-z]+)?)\.\s+(.+)$', text)
    if match:
        return match.group(1).strip(), match.group(2).strip()
    
    # Pattern 3: Multiple authors
    match = re.match(r'^((?:[A-Z][a-z]+(?:\s+[A-Z]\.?)?\s+[A-Z][a-z]+,\s*)+(?:[A-Z][a-z]+(?:\s+[A-Z]\.?)?\s+[A-Z][a-z]+)?)\.\s+(.+)$', text)
    if match:
        return match.group(1).strip(), match.group(2).strip()
    
    # Pattern 4: Short author followed by long title
    parts = text.split('. ', 1)
    if len(parts) == 2 and len(parts[0].strip()) < 60 and len(parts[1].strip()) > 20:
        return parts[0].strip(), parts[1].strip()
    
    return "", text

def detect_category(title, author):
    """Kategoriyani aniqlash"""
    text = (title + " " + author).lower()
    
    categories = {
        "Huquqshunoslik": ["huquq", "huquqshunoslik", "qonun", "konstitutsiya", "sud", "jinoiy", "fuqarolik", "kontinental", "continental", "legal", "law", "yuridik"],
        "Axborot texnologiyalari": ["python", "java", "dasturlash", "algoritm", "web", "kiber", "tarmoq", "security", "programming", "code", "software", "data structures", "algorithms", "matlab", "maple", "computing", "computer"],
        "Matematika": ["matematika", "algebra", "linear algebra", "geometriya", "analiz", "statistika", "calculus", "mathematics", "math"],
        "Fizika": ["fizika", "physics", "quantum", "mechanics"],
        "Kimyo": ["kimyo", "chemistry"],
        "Biologiya": ["biologiya", "biology"],
        "Jahon iqtisodiyoti": ["iqtisodiyot", "economics", "finance", "business", "management"],
        "Pedagogika": ["pedagogika", "education", "teaching"],
        "Ona tili va adabiyot": ["adabiyot", "literature", "tilshunoslik"],
        "Ingliz tili": ["ingliz", "english", "ielts", "toefl"],
        "Tarix": ["tarix", "history", "temur", "bobur"],
        "Falsafa": ["falsafa", "philosophy"],
        "Badiiy adabiyot": ["roman", "novel", "fiction", "hikoya", "qissa"]
    }
    
    for category, keywords in categories.items():
        for kw in keywords:
            if kw in text:
                return category
    
    return "Huquqshunoslik"  # Default

def process_all_sheets():
    print(f"📂 {EXCEL_FILE} o'qilmoqda...")
    wb = openpyxl.load_workbook(EXCEL_FILE, data_only=True)
    
    print(f"📊 Jami listlar: {len(wb.sheetnames)}")
    
    # Barcha kitoblarni yig'ish
    books_dict = defaultdict(lambda: {
        "copies": 0,
        "inventory_numbers": [],
        "years": set(),
        "prices": set(),
        "pages": None,
        "publisher": "",
        "first_row": None
    })
    
    total_rows = 0
    
    for sheet_name in wb.sheetnames:
        ws = wb[sheet_name]
        rows = list(ws.iter_rows(values_only=True))
        
        # Sarlavha qatorini topish
        data_start = None
        for i, row in enumerate(rows[:10], 1):
            if row and ("T/r" in str(row[0]) or "Inventar" in str(row[1] if len(row) > 1 else "")):
                data_start = i
                break
        
        if not data_start:
            print(f"⚠️ {sheet_name}: Sarlavha topilmadi")
            continue
        
        # Ma'lumot qatorlarini o'qish
        sheet_rows = 0
        for row in rows[data_start-1:]:
            if not row or not row[0]:
                continue
            
            sheet_rows += 1
            total_rows += 1
            
            # Ustunlar (rasmdan ko'rinib turibdiki):
            # A(0): T/r
            # B(1): Inventar raqami
            # C(2): ??? (8)
            # D(3): Muallif va sarlavha
            # E(4): Nashr yili
            # F(5): ??? (1)
            # G(6): Narx
            # H(7): Yetkazib bergan
            # I(8): Hujjat raqami
            # J(9): Bo'sh
            # K(10): ??? (34)
            # L(11): Bo'sh
            # M(12): ??? (1)
            # N-P(13-15): Bo'sh
            # Q(16): ISBN
            # R(17): Sahifa soni
            # S(18): Bo'sh
            # T(19): Yetkazib bergan (takror)
            
            author_title = row[3] if len(row) > 3 else ""
            if not author_title:
                continue
            
            author, title = split_author_title(str(author_title))
            
            # Kitob kaliti
            book_key = f"{author}|||{title}"
            
            # Ma'lumotlar
            inventory = row[1] if len(row) > 1 else ""
            year = row[4] if len(row) > 4 else ""
            price = row[6] if len(row) > 6 else ""
            publisher = row[7] if len(row) > 7 else ""
            isbn = row[16] if len(row) > 16 else ""
            pages = row[17] if len(row) > 17 else ""
            
            # Kitob ma'lumotlarini yangilash
            book_data = books_dict[book_key]
            book_data["copies"] += 1
            
            if inventory:
                book_data["inventory_numbers"].append(str(inventory))
            if year:
                book_data["years"].add(str(year))
            if price:
                book_data["prices"].add(str(price).replace(",", "."))
            if publisher:
                book_data["publisher"] = str(publisher)
            if pages and not book_data["pages"]:
                book_data["pages"] = str(pages)
            if isbn and not book_data.get("isbn"):
                book_data["isbn"] = str(isbn).replace("-", "")
            
            if not book_data["first_row"]:
                book_data["first_row"] = {
                    "author": author,
                    "title": title
                }
        
        print(f"✅ {sheet_name}: {sheet_rows} ta qator")
    
    print(f"\n📚 Jami qatorlar: {total_rows}")
    print(f"📖 Noyob kitoblar: {len(books_dict)}")
    
    # Kitoblarni ro'yxatga aylantirish
    books = []
    for book_id, (book_key, book_data) in enumerate(books_dict.items(), 1):
        author = book_data["first_row"]["author"]
        title = book_data["first_row"]["title"]
        category = detect_category(title, author)
        
        # ISBN yoki generatsiya
        isbn = book_data.get("isbn", "")
        barcode = isbn if isbn and len(isbn) >= 10 else f"9789943{str(book_id).zfill(7)}"
        
        # Inventar raqamlari (birinchi 3 tasi)
        inventory_list = book_data["inventory_numbers"][:3]
        inventory_str = ", ".join(inventory_list)
        if len(book_data["inventory_numbers"]) > 3:
            inventory_str += f" (+{len(book_data['inventory_numbers'])-3} ta)"
        
        # Narx (o'rtacha)
        prices = []
        for p in book_data["prices"]:
            try:
                prices.append(float(str(p).replace(",", ".")))
            except (ValueError, TypeError):
                pass
        avg_price = sum(prices) / len(prices) if prices else 0
        
        # Nashr yili
        years = ", ".join(sorted(book_data["years"]))
        
        books.append({
            "id": book_id,
            "title": title,
            "author": author,
            "category": category,
            "year": years,
            "barcode": barcode,
            "isbn": isbn,
            "copies": book_data["copies"],
            "inventory": inventory_str,
            "price": avg_price,
            "pages": book_data["pages"] or "0",
            "publisher": book_data["publisher"],
            "location": f"Zal: 1 | Javon: A | Tokcha: {book_id}"
        })
    
    return books

def export_results(books):
    # CSV eksport
    csv_file = OUTPUT_DIR / "all_books.csv"
    with open(csv_file, "w", encoding="utf-8", newline="") as f:
        fieldnames = ["id", "title", "author", "category", "year", "barcode", "isbn", 
                      "copies", "inventory", "price", "pages", "publisher", "location"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for b in books:
            writer.writerow(b)
    print(f"💾 {csv_file} saqlandi")
    
    # SQL eksport
    sql_file = OUTPUT_DIR / "import_all_books.sql"
    with open(sql_file, "w", encoding="utf-8") as f:
        f.write("-- KitobBor: To'liq Import (63 ta list)\n")
        f.write(f"-- Yaratilgan: {datetime.now().isoformat()}\n")
        f.write(f"-- Jami noyob kitoblar: {len(books)}\n")
        f.write(f"-- Jami nusxalar: {sum(b['copies'] for b in books)}\n\n")
        f.write("BEGIN;\n\n")
        
        # Eski ma'lumotlarni tozalash
        f.write("-- Eski test ma'lumotlarini o'chirish\n")
        f.write("DELETE FROM books WHERE barcode LIKE '9789943%';\n\n")
        
        for b in books:
            title = b["title"].replace("'", "''")
            author = b["author"].replace("'", "''") if b["author"] else "Noma'lum"
            category = b["category"].replace("'", "''")
            barcode = b["barcode"]
            location = b["location"].replace("'", "''")
            inventory = b["inventory"].replace("'", "''")
            pages = b["pages"]
            price = b["price"]
            
            f.write(f"-- {title[:50]}... ({b['copies']} nusxa, {price:,.0f} so'm)\n")
            f.write(f"INSERT INTO books (title, author, category, barcode, location, available, inventory_number, pages, price) VALUES (\n")
            f.write(f"  '{title}',\n")
            f.write(f"  '{author}',\n")
            f.write(f"  '{category}',\n")
            f.write(f"  '{barcode}',\n")
            f.write(f"  '{location}',\n")
            f.write(f"  TRUE,\n")
            f.write(f"  '{inventory}',\n")
            f.write(f"  {pages},\n")
            f.write(f"  {price}\n")
            f.write(f") ON CONFLICT (barcode) DO NOTHING;\n\n")
        
        f.write("COMMIT;\n")
    
    print(f"💾 {sql_file} saqlandi")
    
    # Statistika
    print(f"\n{'='*60}")
    print(f"📊 STATISTIKA")
    print(f"{'='*60}")
    print(f"  Noyob kitoblar: {len(books)}")
    print(f"  Jami nusxalar: {sum(b['copies'] for b in books)}")
    print(f"  O'rtacha narx: {sum(b['price'] for b in books)/len(books):,.0f} so'm")
    
    # Kategoriyalar
    from collections import Counter
    categories = Counter(b["category"] for b in books)
    print(f"\n📚 Kategoriyalar:")
    for cat, count in categories.most_common():
        print(f"  • {cat}: {count} ta kitob")
    
    # Birinchi 10 ta kitob
    print(f"\n📋 Birinchi 10 ta kitob:")
    for b in books[:10]:
        print(f"  {b['id']}. {b['title'][:50]}... — {b['author'][:30]}... [{b['category']}] ({b['copies']} nusxa)")

if __name__ == "__main__":
    books = process_all_sheets()
    if books:
        export_results(books)
        print(f"\n🎯 Bajarildi!")
