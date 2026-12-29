"""
KitobBor — xlsx tozalash + EAN-13 shtrix-kod generatsiya
Foydalanish: python3 generate_barcodes.py kitoblar.xlsx
"""
import sys
import csv
import re
import openpyxl
from datetime import datetime

def generate_ean13(prefix="978", country="9943", publisher="00", book_id=1):
    book_str = str(book_id).zfill(4)[-4:]
    base = f"{prefix}{country}{publisher}{book_str}"
    checksum = 0
    for i, digit in enumerate(base):
        weight = 1 if i % 2 == 0 else 3
        checksum += int(digit) * weight
    checksum = (10 - (checksum % 10)) % 10
    return base + str(checksum)

def looks_like_title(text):
    if not text: return False
    text = str(text).strip()
    words = len(text.split())
    if words >= 3 or len(text) > 25: return True
    if any(ch in text for ch in [":", "(", ")", "—", "–", "«", "»", "'"]): return True
    return False

def looks_like_author(text):
    if not text: return False
    text = str(text).strip()
    words = text.split()
    if 1 <= len(words) <= 4:
        if all(w[0].isupper() for w in words if w[0].isalpha()): return True
    return False

def smart_swap(title, author):
    t_is_title = looks_like_title(title)
    a_is_title = looks_like_title(author)
    t_is_author = looks_like_author(title)
    a_is_author = looks_like_author(author)
    if a_is_title and t_is_author:
        return author, title
    return title, author

CATEGORY_KEYWORDS = {
    "Axborot texnologiyalari": ["python", "java", "dasturlash", "algoritm", "web", "kiber", "tarmoq", "ma'lumotlar", "sun'iy intellekt", "ai", "machine learning", "database", "sql"],
    "Matematika": ["matematika", "algebra", "geometriya", "analiz", "statistika", "ehtimollik", "integral", "differensial"],
    "Fizika": ["fizika", "kvant", "mexanika", "termodinamika", "optika", "elektr", "magnit"],
    "Kimyo": ["kimyo", "organik", "anorganik", "reaksiya", "molekula", "atom"],
    "Biologiya": ["biologiya", "genetika", "ekologiya", "hujayra", "organizm", "evolyutsiya"],
    "Jahon iqtisodiyoti": ["iqtisodiyot", "makro", "mikro", "bozor", "moliya", "bank", "investitsiya"],
    "Huquqshunoslik": ["huquq", "qonun", "konstitutsiya", "sud", "jinoiy", "fuqarolik"],
    "Pedagogika": ["pedagogika", "ta'lim", "tarbiya", "metodika", "psixologiya"],
    "Ona tili va adabiyot": ["ona tili", "grammatika", "adabiyot", "she'riyat", "nasr", "novella"],
    "Ingliz tili": ["ingliz", "english", "ielts", "toefl", "grammar"],
    "Tarix": ["tarix", "amir temur", "buyuk ipak", "sug'd", "xorezm", "bobur"],
    "Falsafa": ["falsafa", "mantik", "etika", "estetika", "al-farobiy", "ibn sino"],
    "Badiiy adabiyot": ["roman", "qissa", "hikoya", "abdulla qodiriy", "o'tkir hoshimov", "sayid ahmad"]
}

def detect_category(title, author):
    text = (title + " " + author).lower()
    for category, keywords in CATEGORY_KEYWORDS.items():
        for kw in keywords:
            if kw in text: return category
    return "Badiiy adabiyot"

def process_xlsx(input_file):
    print(f"📂 {input_file} o'qilmoqda...")
    wb = openpyxl.load_workbook(input_file, data_only=True)
    ws = wb.active
    rows = list(ws.iter_rows(values_only=True))
    if not rows:
        print("❌ Fayl bo'sh!")
        return []
    
    header = [str(h).lower().strip() if h else "" for h in rows[0]]
    print(f"📋 Ustunlar: {header}")
    
    def find_col(*keywords):
        for i, h in enumerate(header):
            if any(k in h for k in keywords): return i
        return None
    
    col_title = find_col("kitob", "nom", "title", "name", "sarlavha")
    col_author = find_col("muallif", "author", "mualif", "yozuvchi")
    col_category = find_col("kategoriya", "janr", "category", "fan")
    col_isbn = find_col("isbn", "kod", "shtrix", "barcode")
    
    print(f"🔍 Topilgan: title={col_title}, author={col_author}, cat={col_category}, isbn={col_isbn}")
    
    if col_title is None or col_author is None:
        print("❌ 'kitob nomi' va 'muallif' ustunlarini topib bo'lmadi!")
        return []
    
    cleaned = []
    swapped_count = 0
    
    for i, row in enumerate(rows[1:], start=2):
        if not row or not row[col_title] or not row[col_author]: continue
        
        raw_title = str(row[col_title]).strip()
        raw_author = str(row[col_author]).strip()
        raw_category = str(row[col_category]).strip() if col_category is not None and row[col_category] else ""
        raw_isbn = str(row[col_isbn]).strip() if col_isbn is not None and row[col_isbn] else ""
        
        clean_title = re.sub(r'\s+', ' ', raw_title).strip()
        clean_author = re.sub(r'\s+', ' ', raw_author).strip()
        
        final_title, final_author = smart_swap(clean_title, clean_author)
        if (final_title, final_author) != (clean_title, clean_author):
            swapped_count += 1
        
        if raw_category and raw_category not in ["", "None", "nan"]:
            final_category = raw_category
        else:
            final_category = detect_category(final_title, final_author)
        
        if raw_isbn and len(raw_isbn) >= 10 and raw_isbn.isdigit():
            barcode = raw_isbn if len(raw_isbn) == 13 else generate_ean13(book_id=i)
        else:
            barcode = generate_ean13(book_id=i)
        
        cleaned.append({
            "title": final_title,
            "author": final_author,
            "category": final_category,
            "barcode": barcode,
            "row": i
        })
    
    print(f"\n✅ {len(cleaned)} ta kitob tozalandi")
    print(f"🔄 {swapped_count} ta qatorda ustunlar almashib edi")
    return cleaned

def export_results(books):
    csv_file = "cleaned_books.csv"
    with open(csv_file, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["title", "author", "category", "barcode"])
        writer.writeheader()
        for b in books:
            writer.writerow(b)
    print(f"💾 {csv_file} saqlandi")
    
    xlsx_file = "cleaned_books.xlsx"
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Kitoblar"
    ws.append(["title", "author", "category", "barcode"])
    for b in books:
        ws.append([b["title"], b["author"], b["category"], b["barcode"]])
    wb.save(xlsx_file)
    print(f"💾 {xlsx_file} saqlandi")
    
    sql_file = "import_books.sql"
    with open(sql_file, "w", encoding="utf-8") as f:
        f.write("-- KitobBor: Kitoblar importi\n")
        f.write(f"-- Yaratilgan: {datetime.now().isoformat()}\n\n")
        for b in books:
            title = b["title"].replace("'", "''")
            author = b["author"].replace("'", "''")
            category = b["category"].replace("'", "''")
            barcode = b["barcode"]
            f.write(f"INSERT INTO books (title, author, category, barcode, available) VALUES ('{title}', '{author}', '{category}', '{barcode}', TRUE) ON CONFLICT (barcode) DO NOTHING;\n")
    print(f"💾 {sql_file} saqlandi")

if __name__ == "__main__":
    input_file = sys.argv[1] if len(sys.argv) > 1 else "kitoblar.xlsx"
    books = process_xlsx(input_file)
    if books:
        export_results(books)
        print("\n🎯 Bajarildi! Endi Supabase SQL Editor'da import_books.sql ni ishga tushiring.")
