from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")
done = []

# 1. Eski galereya bo'limini olib tashlash
old_gallery_start = '<!-- ===== ALIFBO GALEREYASI ===== -->'
old_gallery_end = '</section>'
start_idx = c.find(old_gallery_start)
if start_idx != -1:
    end_idx = c.find(old_gallery_end, start_idx) + len(old_gallery_end)
    c = c[:start_idx] + c[end_idx:]
    done.append("Eski galereya olib tashlandi")

# 2. Yangi mukammal galereya HTML
hero_end = c.find('</section>', c.find('<section id="hero-section"'))
if hero_end != -1:
    hero_end += len('</section>')
    new_gallery = '''
<!-- ===== MUKAMMAL GALEREYA ===== -->
<section class="py-16 bg-gradient-to-br from-slate-50 via-white to-slate-50 border-y border-slate-200">
<div class="max-w-[1380px] mx-auto px-4 sm:px-6 lg:px-8">
<div class="text-center mb-10">
<h2 class="font-extrabold text-3xl sm:text-4xl text-navy tracking-tight mb-3">📚 Kutubxona Fondi</h2>
<p class="text-base text-slate-600 max-w-2xl mx-auto">Alifbo tartibida saralangan kitoblar — suring va yoqqan kitobni bosing</p>
</div>
<div id="perfect-gallery" class="relative">
<div id="gallery-container" class="flex gap-6 overflow-x-auto pb-6 scroll-smooth" style="scrollbar-width: thin; scroll-behavior: smooth;"></div>
<div class="absolute left-0 top-0 bottom-0 w-20 bg-gradient-to-r from-white to-transparent pointer-events-none z-10"></div>
<div class="absolute right-0 top-0 bottom-0 w-20 bg-gradient-to-l from-white to-transparent pointer-events-none z-10"></div>
</div>
<div class="flex justify-center gap-3 mt-8">
<button id="scroll-left" class="px-6 py-2.5 rounded-full bg-navy text-white text-sm font-bold hover:bg-navy-dark transition-all active:scale-95">← Chapga</button>
<button id="scroll-right" class="px-6 py-2.5 rounded-full bg-gold text-white text-sm font-bold hover:bg-gold-dark transition-all active:scale-95">O'ngga →</button>
</div>
</div>
</section>'''
    c = c[:hero_end] + new_gallery + c[hero_end:]
    done.append("Yangi galereya HTML qo'shildi")

# 3. CSS
if ".perfect-book-card" not in c.split('</style>')[0]:
    css = '''
/* Mukammal galereya */
#gallery-container::-webkit-scrollbar { height: 8px; }
#gallery-container::-webkit-scrollbar-track { background: #f1f5f9; border-radius: 4px; }
#gallery-container::-webkit-scrollbar-thumb { background: linear-gradient(to right, #16304b, #b89444); border-radius: 4px; }
.perfect-book-card {
  flex: 0 0 auto;
  width: 180px;
  background: white;
  border-radius: 16px;
  padding: 16px;
  border: 1px solid rgba(184,148,68,0.15);
  box-shadow: 0 4px 16px rgba(22,48,75,0.06);
  transition: all 0.4s cubic-bezier(0.22, 1, 0.36, 1);
  cursor: pointer;
  position: relative;
  overflow: hidden;
}
.perfect-book-card::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 3px;
  background: linear-gradient(to right, #16304b, #b89444);
  opacity: 0;
  transition: opacity 0.3s;
}
.perfect-book-card:hover {
  transform: translateY(-12px) scale(1.03);
  box-shadow: 0 20px 40px rgba(22,48,75,0.15);
  border-color: #b89444;
}
.perfect-book-card:hover::before { opacity: 1; }
.perfect-book-cover {
  height: 140px;
  border-radius: 8px;
  margin-bottom: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  text-align: center;
  padding: 12px;
  position: relative;
  overflow: hidden;
}
.perfect-book-cover::after {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: linear-gradient(135deg, transparent 0%, rgba(255,255,255,0.1) 100%);
}
.perfect-book-title {
  font-size: 12px;
  font-weight: 700;
  color: #16304b;
  line-height: 1.3;
  margin-bottom: 4px;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
.perfect-book-author {
  font-size: 10px;
  color: #64748b;
  margin-bottom: 8px;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
.perfect-book-meta {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 10px;
}
.perfect-book-rating { color: #b89444; font-weight: 700; }
.perfect-book-status {
  padding: 3px 8px;
  border-radius: 999px;
  font-size: 9px;
  font-weight: 700;
}
.status-available { background: #ecfdf5; color: #065f46; }
.status-unavailable { background: #fef2f2; color: #991b1b; }
'''
    se = c.find('</style>')
    c = c[:se] + css + c[se:]
    done.append("CSS qo'shildi")

# 4. JavaScript
if "function renderPerfectGallery" not in c:
    js = '''
// ===== MUKAMMAL GALEREYA =====
function renderPerfectGallery() {
  const container = document.getElementById("gallery-container");
  if (!container) return;
  
  if (!state.books || state.books.length === 0) {
    console.log('PerfectGallery: kutish...', state.books);
    setTimeout(renderPerfectGallery, 800);
    return;
  }
  
  console.log('PerfectGallery: rendering', state.books.length, 'books');
  
  const sorted = state.books.slice().sort((a,b) => a.title.localeCompare(b.title)).slice(0, 30);
  
  container.innerHTML = sorted.map(b => {
    const isAvailable = b.available_copies > 0;
    const coverGradient = Math.random() > 0.5 
      ? 'linear-gradient(135deg, #16304b 0%, #0f2236 100%)' 
      : 'linear-gradient(135deg, #b89444 0%, #96762f 100%)';
    const textColor = Math.random() > 0.5 ? '#d4b46a' : '#ffffff';
    
    return `
      <div class="perfect-book-card" onclick="openBookDetailById(${b.id})">
        <div class="perfect-book-cover" style="background: ${coverGradient};">
          <div style="position: relative; z-index: 2;">
            <div style="font-size: 9px; text-transform: uppercase; letter-spacing: 1px; color: ${textColor}; opacity: 0.8; margin-bottom: 4px;">${escapeHtml((b.category||'').slice(0,10))}</div>
            <div style="font-size: 11px; font-weight: 700; color: ${textColor}; line-height: 1.2;">${escapeHtml(b.title)}</div>
          </div>
        </div>
        <div class="perfect-book-title">${escapeHtml(b.title)}</div>
        <div class="perfect-book-author">${escapeHtml(b.author)}</div>
        <div class="perfect-book-meta">
          <span class="perfect-book-rating">★ ${(b.rating||0).toFixed(1)}</span>
          <span class="perfect-book-status ${isAvailable ? 'status-available' : 'status-unavailable'}">
            ${isAvailable ? '✓ Mavjud' : '✗ Band'}
          </span>
        </div>
      </div>
    `;
  }).join("");
  
  // Scroll tugmalari
  const leftBtn = document.getElementById("scroll-left");
  const rightBtn = document.getElementById("scroll-right");
  if (leftBtn && rightBtn) {
    leftBtn.onclick = () => container.scrollBy({ left: -400, behavior: 'smooth' });
    rightBtn.onclick = () => container.scrollBy({ left: 400, behavior: 'smooth' });
  }
}
'''
    em = c.find("function escapeHtml(str)")
    if em != -1:
        c = c[:em] + js + "\n" + c[em:]
        done.append("JS renderPerfectGallery qo'shildi")

# 5. loadBooks ichida chaqirish
old = "renderBooks(); if (typeof renderAlphaGallery === 'function') renderAlphaGallery();"
new = "renderBooks(); if (typeof renderPerfectGallery === 'function') renderPerfectGallery();"
if old in c:
    c = c.replace(old, new, 1)
    done.append("loadBooks: renderPerfectGallery chaqiruvi")

F.write_text(c, encoding="utf-8")
print("\n=== NATIJA ===")
for d in done: print("•", d)
