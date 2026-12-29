from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")

# init3DDrag ni render3DGallery oxiriga qo'shamiz
old = "start3DAuto();\n}"
new = "start3DAuto();\n  if (typeof init3DDrag === 'function') init3DDrag();\n}"

if old in c:
    c = c.replace(old, new, 1)
    F.write_text(c, encoding="utf-8")
    print("✅ init3DDrag render3DGallery ichiga qo'shildi")
else:
    print("❌ Topilmadi — qo'lda qo'shish kerak")
