from pathlib import Path
import re

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")

# renderCabinetView ni topish - har xil formatlarni sinab ko'ramiz
patterns = [
    ("function renderCabinetView() {\nif (!state.user) return;",
     "function renderCabinetView() {\nif (!state.user) return;\nsetTimeout(loadProfile, 100);"),
    ("function renderCabinetView() {\n  if (!state.user) return;",
     "function renderCabinetView() {\n  if (!state.user) return;\n  setTimeout(loadProfile, 100);"),
    ("function renderCabinetView() {",
     "function renderCabinetView() {\n  setTimeout(loadProfile, 100);"),
]

fixed = False
for old, new in patterns:
    if old in c:
        c = c.replace(old, new, 1)
        fixed = True
        print("[OK] renderCabinetView'ga loadProfile qo'shildi")
        break

if not fixed:
    print("[WARN] renderCabinetView topilmadi - grep bilan tekshirish kerak")

F.write_text(c, encoding="utf-8")
