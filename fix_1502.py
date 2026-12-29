from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")

# Faqat 1502-qatordagi muammoli qatorni tuzatish
# Eski: Hozircha o'qish tarixi yo'q
# Yangi: Hozircha oqish tarixi yoq
c = c.replace("Hozircha o'qish tarixi yo'q", "Hozircha oqish tarixi yoq")

F.write_text(c, encoding="utf-8")
print("[OK] 1502-qator tuzatildi")
