from pathlib import Path
import re

F = Path("backend/main.py")
c = F.read_text(encoding="utf-8")

# 1. /start dagi reply_markup=kb ni olib tashlash (tugmasiz qilish)
c = re.sub(r',\s*reply_markup=kb\)', ')', c)

# 2. Ishlatilmaydigan kb blokini tozalash
c = re.sub(r'\s*kb = \{"inline_keyboard":.*?\]\]\}', '', c, flags=re.DOTALL)

F.write_text(c, encoding="utf-8")
print("[OK] /start endi F AQAT salom matni (tugmasiz)")
print("reply_markup=kb qoldiq:", c.count("reply_markup=kb"))
