from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")

# Muammoli qatorni tuzatish
old = "} switchView(\"cabinet\"); }"
new = "}"

if old in c:
    c = c.replace(old, new, 1)
    F.write_text(c, encoding="utf-8")
    print("[OK] 911-qator tuzatildi")
else:
    print("[WARN] Muammoli qator topilmadi")
