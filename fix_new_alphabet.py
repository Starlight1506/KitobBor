from pathlib import Path
import re

# Yangi alifbo harflari
NEW_ALPHABET = {
    "O'": "Ö",
    "G'": "Ğ",
    "Sh": "Ş",
    "Ch": "Ç",
}

# Unicode apostrof (JS'da xato bermaydi)
UNICODE_APOSTROPHE = "ʼ"  # U+02BC

def convert_to_new_alphabet(text):
    # 1. Yangi alifbo harflarini qo'llash
    for old, new in NEW_ALPHABET.items():
        text = text.replace(old, new)
    
    # 2. Qolgan apostroflarni Unicode'ga almashtirish
    # Faqat so'z ichidagi apostroflar (masalan: ta'lim, yo'q, o'tdi)
    text = re.sub(r"(?<=\w)'(?=\w)", UNICODE_APOSTROPHE, text)
    
    return text

# Frontend
F = Path("frontend/index.html")
if F.exists():
    c = F.read_text(encoding="utf-8")
    c = convert_to_new_alphabet(c)
    F.write_text(c, encoding="utf-8")
    print("[OK] frontend/index.html yangi alifboga o'tdi")

# Backend
B = Path("backend/main.py")
if B.exists():
    bc = B.read_text(encoding="utf-8")
    bc = convert_to_new_alphabet(bc)
    B.write_text(bc, encoding="utf-8")
    print("[OK] backend/main.py yangi alifboga o'tdi")

# app.js
A = Path("frontend/app.js")
if A.exists():
    ac = A.read_text(encoding="utf-8")
    ac = convert_to_new_alphabet(ac)
    A.write_text(ac, encoding="utf-8")
    print("[OK] frontend/app.js yangi alifboga o'tdi")

print("\n✅ Yangi alifbo qo'llandi:")
print("   O' → Ö, G' → Ğ, Sh → Ş, Ch → Ç")
print("   Qolgan apostroflar → Unicode ʼ (JS xato bermaydi)")
