# -*- coding: utf-8 -*-
import csv
from pathlib import Path

SRC = Path("processed_books/all_books_fixed.csv")
DST = Path("supabase_import.csv")

def clean(text):
    """Barcha muammo belgilarni tozalash"""
    if not text:
        return ""
    t = str(text)
    # Muammo belgilar
    for ch in ['\u2190', '\u2192', '\u2191', '\u2193', '\u2022', '\u2026']:
        t = t.replace(ch, '')
    # Qo'shtirnoqlar va tire
    t = t.replace('\u2013', '-').replace('\u2014', '-')
    t = t.replace('\u2018', "'").replace('\u2019', "'")
    t = t.replace('\u201c', '"').replace('\u201d', '"')
    # Yangi qator va tab
    t = t.replace('\n', ' ').replace('\r', ' ').replace('\t', ' ')
    # Ko'p bo'sh joylarni bitta qilish
    while '  ' in t:
        t = t.replace('  ', ' ')
    return t.strip()

rows = []
with open(SRC, "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for r in reader:
        title = clean(r["title"])
        if len(title) < 5:
            continue
        rows.append({
            "title": title,
            "author": clean(r["author"]) or "Noma'lum",
            "category": clean(r["category"]),
            "barcode": clean(r["barcode"]),
            "location": clean(r["location"]),
            "available": "true",
            "inventory_number": clean(r["inventory"]),
            "pages": r["pages"] if r["pages"].isdigit() else "0",
            "price": r["price"] if r["price"] else "0",
            "year": clean(r.get("year", "")),
            "publisher": clean(r.get("publisher", "")),
            "isbn": clean(r.get("isbn", "")),
            "copies": r["copies"] if r.get("copies", "1").isdigit() else "1"
        })

# Barcode bo'yicha duplikatlarni olib tashlash
seen = set()
unique = []
for r in rows:
    if r["barcode"] not in seen:
        seen.add(r["barcode"])
        unique.append(r)

# CSV yozish (UTF-8 BOM bilan - Excel/Supabase uchun)
with open(DST, "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=list(unique[0].keys()))
    writer.writeheader()
    writer.writerows(unique)

print(f"[OK] {len(unique)} ta kitob {DST} ga yozildi")
print(f"[INFO] Ustunlar: {list(unique[0].keys())}")
