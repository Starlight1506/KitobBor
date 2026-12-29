from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")
done = []

# TDZ xatosi: label: translations[currentLang]?.all || "Barchasi" → label: "Barchasi"
old_label = '{ id: "all", label: translations[currentLang]?.all || "Barchasi",'
new_label = '{ id: "all", label: "Barchasi",'
if old_label in c:
    c = c.replace(old_label, new_label, 1)
    done.append("TDZ xatosi tuzatildi (label statik qilindi)")
else:
    done.append("WARN: eski label topilmadi")

F.write_text(c, encoding="utf-8")
print("\n=== NATIJA ===")
for d in done: print("•", d)
