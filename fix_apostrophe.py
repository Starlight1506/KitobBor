from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")

# Apostrofni o'zbekcha tirnoq bilan almashtirish (yoki olib tashlash)
c = c.replace("O'qish tarixi", "Oqish tarixi")
c = c.replace("O'qish", "Oqish")
c = c.replace("O'qilmoqda", "Oqilmoqda")

F.write_text(c, encoding="utf-8")
print("[OK] Apostroflar tuzatildi")
