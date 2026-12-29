from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")
done = []

# 1. renderAlphaGallery retry mantiqini kuchaytirish
old_retry = """if (!state.books || state.books.length === 0) {
    setTimeout(renderAlphaGallery, 500);
    return;
  }"""
new_retry = """if (!state.books || state.books.length === 0) {
    console.log('AlphaGallery: books not loaded yet, retrying...');
    setTimeout(renderAlphaGallery, 1000);
    return;
  }
  console.log('AlphaGallery: rendering', state.books.length, 'books');"""
if old_retry in c:
    c = c.replace(old_retry, new_retry, 1)
    done.append("Retry mantiği kuchaytirildi")

# 2. loadBooks ichida chaqiruvni tekshirish
if "renderAlphaGallery()" not in c:
    # loadBooks oxiriga qo'shamiz
    marker = "renderBooks();"
    if marker in c:
        c = c.replace(marker, "renderBooks();\n  if (typeof renderAlphaGallery === 'function') renderAlphaGallery();", 1)
        done.append("loadBooks ichiga qo'shildi")

# 3. CSS - kitoblarni ko'rinadigan qilish
if ".alpha-book-card { display: none" in c or ".alpha-book-card { visibility: hidden" in c:
    c = c.replace(".alpha-book-card { display: none", ".alpha-book-card { display: block", 1)
    c = c.replace(".alpha-book-card { visibility: hidden", ".alpha-book-card { visibility: visible", 1)
    done.append("CSS visibility tuzatildi")

# 4. Gallery container'ga min-height qo'shish
if 'id="alpha-gallery"' in c and "min-height" not in c.split('id="alpha-gallery"')[1][:200]:
    c = c.replace('id="alpha-gallery" class="flex gap-4', 'id="alpha-gallery" class="flex gap-4" style="min-height: 200px;"', 1)
    done.append("Min-height qo'shildi")

F.write_text(c, encoding="utf-8")
print("\n=== NATIJA ===")
for d in done: print("•", d)
