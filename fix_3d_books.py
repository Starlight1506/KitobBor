from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")
done = []

# 1. CSS tuzatish - kitoblarni ko'rinadigan qilish
if ".kb3d-book .hardcover-book" not in c:
    css_fix = '''
.kb3d-book .hardcover-book { box-shadow: 0 10px 30px rgba(0,0,0,0.5); }
.kb3d-shelf-top .kb3d-book { transform: translateY(20px); }
.kb3d-shelf-bottom .kb3d-book { transform: translateY(-20px); }
'''
    se = c.find('</style>')
    c = c[:se] + css_fix + c[se:]
    done.append("CSS tuzatildi")

# 2. render3DGallery ni tekshirish - kitoblar bo'lmasa retry
old_render = "function render3DGallery() {"
new_render = """function render3DGallery() {
  if (!state.books || state.books.length === 0) {
    setTimeout(render3DGallery, 500);
    return;
  }"""
if old_render in c:
    c = c.replace(old_render, new_render, 1)
    done.append("render3DGallery retry qo'shildi")

# 3. Scene height'ni oshirish
if "height: 460px" in c:
    c = c.replace("height: 460px", "height: 520px", 1)
    done.append("Scene height 460→520px")

F.write_text(c, encoding="utf-8")
print("\n=== NATIJA ===")
for d in done: print("•", d)
