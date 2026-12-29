from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")
done = []

# 1. 3D galereya bo'limini topish va olib tashlash
start = c.find('<!-- ===== 3D KORIDOR GALEREYASI ===== -->')
if start != -1:
    end = c.find('</section>', start) + len('</section>')
    c = c[:start] + c[end:]
    done.append("3D galereya olib tashlandi")

# 2. Yangi oddiy galereya qo'shish (hero'dan keyin)
hs = c.find('<section id="hero-section"')
if hs != -1:
    i, depth, he = hs, 0, None
    while i < len(c):
        if c.startswith('<section', i): depth += 1; i += 8
        elif c.startswith('</section>', i):
            depth -= 1
            if depth == 0: he = i + 10; break
            i += 10
        else: i += 1
    
    if he:
        new_gallery = '''
<!-- ===== ALIFBO GALEREYASI ===== -->
<section class="py-12 bg-gradient-to-b from-slate-50 to-white border-y border-slate-200">
<div class="max-w-[1380px] mx-auto px-4 sm:px-6 lg:px-8">
<div class="flex items-end justify-between mb-6">
<div>
<h2 class="font-extrabold text-2xl sm:text-3xl text-navy tracking-tight">📚 Alifbo tartibida kitoblar</h2>
<p class="text-sm text-slate-500 mt-2">Suring va yoqqan kitobni bosing — ma'lumoti chiqadi</p>
</div>
</div>
<div id="alpha-gallery" class="flex gap-4 overflow-x-auto pb-4 scroll-smooth" style="scrollbar-width: thin;"></div>
<p class="text-center text-xs text-slate-400 mt-4">← sichqoncha bilan suring →</p>
</div>
</section>'''
        c = c[:he] + new_gallery + c[he:]
        done.append("Yangi galereya HTML qo'shildi")

# 3. CSS qo'shish
if "alpha-gallery" not in c.split('</style>')[0]:
    css = '''
#alpha-gallery::-webkit-scrollbar { height: 6px; }
#alpha-gallery::-webkit-scrollbar-thumb { background: #b89444; border-radius: 3px; }
.alpha-book-card {
  flex: 0 0 auto;
  width: 140px;
  cursor: pointer;
  transition: all 0.3s ease;
  background: white;
  border-radius: 12px;
  padding: 12px;
  border: 1px solid rgba(184,148,68,0.2);
  box-shadow: 0 4px 12px rgba(22,48,75,0.08);
}
.alpha-book-card:hover {
  transform: translateY(-8px);
  box-shadow: 0 12px 24px rgba(22,48,75,0.15);
  border-color: #b89444;
}
'''
    se = c.find('</style>')
    c = c[:se] + css + c[se:]
    done.append("CSS qo'shildi")

# 4. JS render funksiyasi
if "function renderAlphaGallery" not in c:
    js = '''
function renderAlphaGallery() {
  const gallery = document.getElementById("alpha-gallery");
  if (!gallery) return;
  if (!state.books || state.books.length === 0) {
    setTimeout(renderAlphaGallery, 500);
    return;
  }
  const sorted = state.books.slice().sort((a,b) => a.title.localeCompare(b.title)).slice(0, 24);
  gallery.innerHTML = sorted.map(b => `
    <div class="alpha-book-card" onclick="openBookDetailById(${b.id})">
      <div class="hardcover-book ${Math.random()>0.5?'gold-variant':''} h-[120px] p-2 mb-2">
        <div class="hardcover-inner-frame h-full rounded flex flex-col items-center justify-center text-center p-1">
          <span class="text-[7px] uppercase tracking-wider text-gold-light font-bold">${escapeHtml((b.category||'').slice(0,8))}</span>
          <span class="font-serif text-[10px] font-bold text-white leading-tight mt-1 line-clamp-3">${escapeHtml(b.title)}</span>
        </div>
      </div>
      <p class="text-[10px] font-bold text-navy line-clamp-2 leading-tight">${escapeHtml(b.title)}</p>
      <p class="text-[9px] text-slate-500 mt-0.5 truncate">${escapeHtml(b.author)}</p>
      <div class="flex items-center justify-between mt-1.5">
        <span class="text-[9px] text-gold">★ ${(b.rating||0).toFixed(1)}</span>
        <span class="text-[8px] px-1.5 py-0.5 rounded-full ${b.available_copies>0?'bg-emerald-100 text-emerald-700':'bg-rose-100 text-rose-700'} font-bold">${b.available_copies>0?'Mavjud':'Band'}</span>
      </div>
    </div>
  `).join("");
}
'''
    em = c.find("function escapeHtml(str)")
    if em != -1:
        c = c[:em] + js + "\n" + c[em:]
        done.append("JS renderAlphaGallery qo'shildi")

# 5. loadBooks ichida chaqirish
old = "renderBooks(); if (typeof render3DGallery === 'function') render3DGallery();"
new = "renderBooks(); if (typeof renderAlphaGallery === 'function') renderAlphaGallery();"
if old in c:
    c = c.replace(old, new, 1)
    done.append("loadBooks: renderAlphaGallery chaqiruvi")

F.write_text(c, encoding="utf-8")
print("\n=== NATIJA ===")
for d in done: print("•", d)
