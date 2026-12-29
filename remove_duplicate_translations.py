from pathlib import Path
import re

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")

# Barcha translations obyektlarini topish
pattern = r'// ===== I18N TRANSLATIONS =====\s*const translations = \{.*?\n\};'
matches = list(re.finditer(pattern, c, re.DOTALL))

print(f"Topildi: {len(matches)} ta translations obyekti")

if len(matches) > 1:
    # Birinchi obyektni saqlab, qolganlarini olib tashlash
    # Oxirgi obyektni saqlaymiz (eng to'liq bo'lishi kerak)
    for i, match in enumerate(matches[:-1]):
        start, end = match.span()
        c = c[:start] + c[end:]
        print(f"✓ Duplikat #{i+1} olib tashlandi")
    
    print(f"\n✅ {len(matches)-1} ta duplikat olib tashlandi, 1 ta qoldi")
elif len(matches) == 1:
    print("✅ Faqat 1 ta translations obyekti bor (to'g'ri)")
else:
    print("❌ Translations obyekti topilmadi")

F.write_text(c, encoding="utf-8")
