from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")
done = []

# ===== 1. CSS 3D galereya =====
if "kb-gallery-track" not in c:
    css = '''
/* ===== 3D BESTSELLER GALEREYASI ===== */
.kb-gallery { perspective: 1400px; }
.kb-gallery-track {
  display: flex; gap: 30px; overflow-x: auto;
  scroll-snap-type: x mandatory; padding: 34px 24px 54px;
  transform-style: preserve-3d;
}
.kb-gallery-track::-webkit-scrollbar { height: 8px; }
.kb-gallery-track::-webkit-scrollbar-thumb { background: #cbd5e1; border-radius: 999px; }
.kb-shelf-item {
  scroll-snap-align: center; flex: 0 0 auto;
  transform-style: preserve-3d; cursor: pointer;
  transition: transform .45s cubic-bezier(.22,1,.36,1), filter .3s ease;
  filter: drop-shadow(0 10px 18px rgba(22,48,75,0.18));
}
.kb-shelf-item:hover {
  transform: translateZ(70px) rotateY(-9deg) scale(1.07);
  z-index: 6; filter: drop-shadow(0 22px 30px rgba(184,148,68,0.35));
}
.kb-shelf-item .hardcover-book { transition: transform .45s cubic-bezier(.22,1,.36,1); }
.kb-gallery-title { position: relative; }
.kb-gallery-title::before {
  content: ''; position: absolute; left: 0; bottom: -6px;
  width: 54px; height: 3px; background: linear-gradient(to right,#b89444,transparent); border-radius: 2px;
}
'''
    se = c.find('</style>')
    if se != -1:
        c = c[:se] + css + c[se:]
        done.append("CSS 3D galereya qo'shildi")
    else:
        done.append("WARN: </style> topilmadi")
else:
    done.append("CSS allaqachon bor")

# ===== 2. HTML bo'lim (hero'dan keyin, catalog'dan oldin) =====
if 'id="kb-gallery-track"' not in c:
    html = '''
<!-- ===== 3D BESTSELLER GALEREYASI ===== -->
<section class="max-w-[1380px] w-full mx-auto px-4 sm:px-6 lg:px-8 pt-12">
  <div class="flex items-end justify-between gap-4 mb-2">
    <div>
      <h2 class="kb-gallery-title font-extrabold text-2xl sm:text-3xl text-navy tracking-tight">🔥 Haftaning bestsellerlari</h2>
      <p class="text-sm text-slate-500 mt-3">Talabalar eng ko'p o'qigan va yuqori baholagan kitoblar — javon bo'ylab suring</p>
    </div>
    <button type="button" onclick="scrollToCatalog()" class="hidden sm:inline-flex items-center gap-1.5 px-5 py-2.5 rounded-full bg-navy hover:bg-navy-dark text-white text-sm font-bold transition-all active:scale-95 shrink-0">Barchasi →</button>
  </div>
  <div class="kb-gallery">
    <div id="kb-gallery-track" class="kb-gallery-track"></div>
  </div>
</section>
'''
    marker = '<main id="catalog-section"'
    idx = c.find(marker)
    if idx != -1:
        c = c[:idx] + html + c[idx:]
        done.append("HTML galereya bo'limi qo'shildi")
    else:
        done.append("WARN: catalog marker topilmadi")
else:
    done.append("HTML allaqachon bor")

# ===== 3. JS render funksiyasi =====
if "function renderBestsellerGallery" not in c:
    js = '''
function renderBestsellerGallery() {
  const track = document.getElementById("kb-gallery-track");
  if (!track) return;
  const scored = state.books.map(b => {
    const loans = (b.active_loans || 0) + (b.active_reservations || 0);
    return Object.assign({}, b, { _score: (b.rating || 0) * 10 + loans * 2 });
  }).sort((a, b) => b._score - a._score).slice(0, 12);
  track.innerHTML = scored.map((b, i) => {
    const gold = i % 2 === 1;
    const avail = b.available_copies !== undefined ? b.available_copies : (b.is_available ? 1 : 0);
    const badge = avail > 0
      ? '<span class="inline-block px-2 py-0.5 rounded-full bg-emerald-50 text-emerald-700 text-[9px] font-bold border border-emerald-200">🟢 Mavjud</span>'
      : '<span class="inline-block px-2 py-0.5 rounded-full bg-rose-50 text-rose-700 text-[9px] font-bold border border-rose-200">🔴 Band</span>';
    return `<div class="kb-shelf-item" onclick="openBookDetailById(${b.id})" title="${escapeHtml(b.title)}">
      <div class="hardcover-book ${gold ? 'gold-variant' : ''} w-[150px] h-[212px] p-3">
        <div class="hardcover-inner-frame h-full rounded p-2 flex flex-col items-center justify-between text-center">
          <span class="text-[8px] uppercase tracking-widest text-gold-light font-bold">${escapeHtml(b.category)}</span>
          <div class="my-auto px-1">
            <h4 class="font-serif font-bold text-white text-[13px] leading-snug line-clamp-3">${escapeHtml(b.title)}</h4>
            <p class="text-[10px] text-slate-300 mt-1.5 truncate">${escapeHtml(b.author)}</p>
          </div>
          <span class="text-[10px] font-mono text-gold-light">★ ${b.rating.toFixed(1)}</span>
        </div>
      </div>
      <div class="text-center mt-3 space-y-1">
        <div><span class="inline-block px-2.5 py-0.5 rounded-full bg-gold text-white text-[9px] font-bold">⭐ Bestseller</span></div>
        ${badge}
      </div>
    </div>`;
  }).join("");
}
'''
    # escapeHtml oldiga qo'shamiz
    em = c.find("function escapeHtml(str)")
    if em != -1:
        c = c[:em] + js + "\n" + c[em:]
        done.append("JS renderBestsellerGallery qo'shildi")
    else:
        done.append("WARN: escapeHtml topilmadi")
else:
    done.append("JS allaqachon bor")

# ===== 4. loadBooks ichida chaqirish =====
old_call = "renderBooks(); if (typeof renderDailyRecommendation === 'function') renderDailyRecommendation();"
new_call = "renderBooks(); renderBestsellerGallery(); if (typeof renderDailyRecommendation === 'function') renderDailyRecommendation();"
if old_call in c and "renderBestsellerGallery();" not in c.replace("function renderBestsellerGallery", ""):
    c = c.replace(old_call, new_call, 1)
    done.append("loadBooks: chaqtiruv qo'shildi")
elif "renderBestsellerGallery();" in c:
    done.append("Chaqtiruv allaqachon bor")
else:
    done.append("WARN: loadBooks chaqtiruv joyi topilmadi")

F.write_text(c, encoding="utf-8")
print("\n=== NATIJA ===")
for d in done:
    print("•", d)
