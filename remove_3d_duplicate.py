from pathlib import Path
import re

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")

# 3D galereya o'zgaruvchilari va funksiyalarini topish
patterns = [
    r'let kb3dPos = 0, kb3dDir = 1, kb3dAnim = null, kb3dDragging = false, kb3dLastX = 0, kb3dVel = 0;\s*',
    r'function render3DGallery\(\) \{.*?\n\}\s*function start3DAuto\(\) \{.*?\n\}\s*function init3DDrag\(\) \{.*?\n\}\s*',
]

for pattern in patterns:
    matches = list(re.finditer(pattern, c, re.DOTALL))
    if len(matches) > 1:
        # Birinchi va oxirgi saqlab, o'rtadagilarni olib tashlash
        for i, match in enumerate(matches[1:-1], 1):
            start, end = match.span()
            c = c[:start] + c[end:]
            print(f"✓ Duplikat #{i} olib tashlandi")
        print(f"✅ {len(matches)-1} ta duplikat olib tashlandi")
    elif len(matches) == 1:
        print("✅ Faqat 1 ta (to'g'ri)")
    else:
        print("❌ Topilmadi")

F.write_text(c, encoding="utf-8")
