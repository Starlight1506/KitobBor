from pathlib import Path
import re

F = Path("backend/main.py")
c = F.read_text(encoding="utf-8")

# Eski CORS bloki
old_block = re.search(
    r'ALLOWED_ORIGINS = os\.getenv\(\s*"ALLOWED_ORIGINS",.*?\n\)\.split\(","\)\n\napp\.add_middleware\(\s*CORSMiddleware,.*?\n\)',
    c, re.DOTALL
)

NEW_BLOCK = '''# ============================================================
# CORS — barcha vercel subdomain + localhost ga ruxsat
# ============================================================
app.add_middleware(
    CORSMiddleware,
    allow_origin_regex=r"https://.*\\.vercel\\.app|http://localhost:\\d+|http://127\\.0\\.0\\.1:\\d+",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["*"],
)'''

if old_block:
    c = c[:old_block.start()] + NEW_BLOCK + c[old_block.end():]
    F.write_text(c, encoding="utf-8")
    print("[OK] CORS regex bilan almashtirildi")
else:
    print("[WARN] Eski blok topilmadi, qo'lda tekshirish kerak")
