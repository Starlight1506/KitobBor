from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")
done = []

# ===== 1. CSS =====
if "kb-topbar" not in c:
    css = '''
/* ===== YANGI HERO (1-dizayn, navy/oltin) ===== */
.kb-topbar { background:#0f2236; color:#d4b46a; font-size:11px; font-weight:700; letter-spacing:.04em; }
.kb-hero-badge { display:inline-flex; align-items:center; gap:8px; padding:6px 14px; border-radius:999px; background:#fff; border:1px solid rgba(184,148,68,.4); font-size:11px; font-weight:800; color:#96762f; text-transform:uppercase; letter-spacing:.08em; }
.kb-hero-h1 { font-family:'Playfair Display',serif; font-weight:700; line-height:1.15; }
.kb-cta { display:inline-flex; align-items:center; gap:10px; padding:14px 28px; border-radius:999px; background:#16304b; color:#fff; font-weight:800; font-size:14px; transition:all .25s; box-shadow:0 10px 24px -8px rgba(22,48,75,.4); }
.kb-cta:hover { background:#0f2236; transform:translateY(-2px); }
.kb-feat { display:flex; align-items:center; gap:10px; font-size:12px; font-weight:700; color:#475569; }
.kb-feat-ic { width:38px; height:38px; border-radius:50%; background:#fff; border:1px solid rgba(184,148,68,.35); display:flex; align-items:center; justify-content:center; color:#96762f; flex-shrink:0; }
.kb-nfc-card { position:absolute; right:-8px; top:14px; width:210px; background:#fff; border-radius:20px; padding:16px; box-shadow:0 24px 48px -12px rgba(22,48,75,.3); border:1px solid rgba(184,148,68,.35); z-index:20; }
.kb-nfc-tag { display:inline-block; padding:3px 10px; border-radius:999px; background:#16304b; color:#d4b46a; font-size:9px; font-weight:800; letter-spacing:.08em; }
.kb-book-stack { display:flex; align-items:flex-end; justify-content:center; gap:10px; padding:20px 0; }
'''
    se = c.find('</style>')
    c = c[:se] + css + c[se:]
    done.append("CSS qo'shildi")

# ===== 2. Yuqori chiziq (header'dan oldin) =====
if 'class="kb-topbar"' not in c:
    topbar = '''<div class="kb-topbar"><div class="max-w-[1380px] mx-auto px-4 py-2 flex items-center justify-between gap-2"><span class="flex items-center gap-2"><svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M8.288 15.038a5.25 5.25 0 017.424 0M5.106 11.856c3.807-3.808 9.98-3.808 13.788 0M1.924 8.674c5.565-5.565 14.587-5.565 20.152 0M12.53 18.22l-.53.53-.53-.53a.75.75 0 011.06 0z"/></svg> NFC VA WEB ORQALI KUTUBXONANI RAQAMLASHTIRISH</span><span class="hidden md:flex items-center gap-2">🏛️ TALABALAR VA OTM KUTUBXONALARI UCHUN</span></div></div>
'''
    h = c.find('<header')
    if h != -1:
        c = c[:h] + topbar + c[h:]
        done.append("Yuqori chiziq qo'shildi")

# ===== 3. Hero'ni almashtirish (IDlar saqlanadi!) =====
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
        new_hero = '''<section id="hero-section" class="relative overflow-hidden bg-canvas border-b border-slate-200/60">
<div class="max-w-[1380px] mx-auto px-4 sm:px-6 lg:px-8 py-12 lg:py-16">
<div class="grid grid-cols-1 lg:grid-cols-2 gap-12 items-center">
<div class="space-y-6">
<span class="kb-hero-badge">✨ Yangi avvalgi kutubxona tizimi</span>
<h1 class="kb-hero-h1 text-4xl sm:text-5xl lg:text-[54px] text-navy">Kutubxonadagi har bir kitob — <span class="text-gold">bir tegishda.</span></h1>
<p class="text-base sm:text-lg leading-relaxed text-slate-600 max-w-xl">Talabalar uchun onlayn katalog, 2 soatlik masofadan kitob bron qilish va NFC karta orqali <span class="font-bold text-navy">3 soniyada</span> kutubxonadan olish tizimi.</p>
<form onsubmit="handleHeroSearchSubmit(event)" class="max-w-xl">
<div class="flex items-center bg-white rounded-full border-2 border-gold/55 focus-within:border-gold shadow-soft overflow-hidden">
<input type="text" id="hero-search-input" oninput="handleSearchInput(this.value)" placeholder="Kitob nomi, muallif, ISBN..." class="w-full py-3.5 pl-6 pr-2 text-sm text-navy placeholder:text-slate-400 bg-transparent focus:outline-none"/>
<button type="submit" aria-label="Qidirish" class="px-6 py-3.5 bg-gold hover:bg-gold-dark text-white transition-colors shrink-0">
<svg class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="2.4" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M21 21l-4.35-4.35m0 0A7.5 7.5 0 1010.5 18a7.5 7.5 0 006.15-3.35z"/></svg>
</button>
</div>
</form>
<button type="button" onclick="scrollToCatalog()" class="kb-cta">KITOB BRON QILISH <span>→</span></button>
<div class="grid grid-cols-2 sm:grid-cols-4 gap-4 pt-4">
<div class="kb-feat"><span class="kb-feat-ic">📡</span><div><div>NFC Autentifikatsiya</div><div class="text-[10px] font-medium text-slate-400">3 soniyada olib chiqish</div></div></div>
<div class="kb-feat"><span class="kb-feat-ic">📚</span><div><div>Onlayn Katalog</div><div class="text-[10px] font-medium text-slate-400">15 000+ kitob bazasi</div></div></div>
<div class="kb-feat"><span class="kb-feat-ic">⏱️</span><div><div>2 Soatlik Bron</div><div class="text-[10px] font-medium text-slate-400">Kafolatlangan navbat</div></div></div>
<div class="kb-feat"><span class="kb-feat-ic">📊</span><div><div>Real-time Nazorat</div><div class="text-[10px] font-medium text-slate-400">Kutubxona monitoring</div></div></div>
</div>
</div>
<div class="relative flex items-center justify-center min-h-[380px]">
<div class="kb-book-stack">
<div class="hardcover-book w-[92px] h-[240px] p-2 rotate-[-4deg]"><div class="hardcover-inner-frame h-full rounded flex flex-col items-center justify-center text-center"><span class="text-[8px] uppercase tracking-widest text-gold-light font-bold">IT</span><span class="font-serif text-[12px] font-bold text-white leading-tight mt-1 px-1">Python &amp; AI</span></div></div>
<div class="hardcover-book gold-variant w-[100px] h-[260px] p-2 rotate-[2deg]"><div class="hardcover-inner-frame h-full rounded flex flex-col items-center justify-center text-center"><span class="text-[8px] uppercase tracking-widest text-gold-light font-bold">Adabiyot</span><span class="font-serif text-[13px] font-bold text-white leading-tight mt-1 px-1">Ötkan Kunlar</span></div></div>
<div class="hardcover-book w-[92px] h-[240px] p-2 rotate-[6deg]"><div class="hardcover-inner-frame h-full rounded flex flex-col items-center justify-center text-center"><span class="text-[8px] uppercase tracking-widest text-gold-light font-bold">Tarix</span><span class="font-serif text-[12px] font-bold text-white leading-tight mt-1 px-1">Temur Tuzuklari</span></div></div>
</div>
<div class="kb-nfc-card">
<span class="kb-nfc-tag">NFC TAYYOR</span>
<div class="mt-3 flex items-center gap-3">
<div class="hardcover-book w-[52px] h-[72px] p-1 shrink-0"><div class="hardcover-inner-frame h-full rounded flex items-center justify-center"><span class="font-serif text-[8px] font-bold text-white text-center px-0.5" id="hero-nfc-mini">📖</span></div></div>
<div class="min-w-0">
<h4 class="font-bold text-sm text-navy leading-tight line-clamp-2" id="hero-nfc-title">Kitob nomi</h4>
<p class="text-xs text-slate-500 mt-0.5" id="hero-nfc-author">Muallif</p>
<p class="text-xs font-bold text-emerald-600 mt-1" id="hero-nfc-avail">Mavjud: 1 dona</p>
</div>
</div>
<button type="button" id="hero-nfc-btn" onclick="reserveBook(1)" class="mt-3 w-full py-2.5 rounded-full bg-navy hover:bg-navy-dark text-white text-xs font-bold transition-colors">BRON QILISH</button>
<p class="text-[10px] text-slate-400 text-center mt-1.5">2 soatga band qilish</p>
</div>
</div>
</div>
</div>
</section>'''
        c = c[:hs] + new_hero + c[he:]
        done.append("Hero almashtirildi (IDlar saqlangan)")
else:
    done.append("WARN: hero-section topilmadi")

# ===== 4. NFC kartani jonli ma'lumot bilan to'ldirish =====
if "function renderHeroNfcCard" not in c:
    js = '''
function renderHeroNfcCard() {
  const t = document.getElementById("hero-nfc-title");
  if (!t) return;
  const scored = state.books.map(b => Object.assign({}, b, { _s: (b.rating||0)*10 + ((b.active_loans||0)+(b.active_reservations||0))*2 })).sort((a,b)=>b._s-a._s);
  const b = scored[0];
  if (!b) return;
  document.getElementById("hero-nfc-title").textContent = b.title;
  document.getElementById("hero-nfc-author").textContent = b.author;
  const av = b.available_copies !== undefined ? b.available_copies : (b.is_available ? 1 : 0);
  document.getElementById("hero-nfc-avail").textContent = av > 0 ? "Mavjud: " + av + " dona" : "Band qilingan";
  document.getElementById("hero-nfc-avail").className = "text-xs font-bold mt-1 " + (av > 0 ? "text-emerald-600" : "text-rose-600");
  const btn = document.getElementById("hero-nfc-btn");
  btn.onclick = function(){ reserveBook(b.id); };
  btn.textContent = av > 0 ? "BRON QILISH" : "NAVBATGA YOZILISH";
}
'''
    em = c.find("function escapeHtml(str)")
    if em != -1:
        c = c[:em] + js + "\n" + c[em:]
        done.append("renderHeroNfcCard qo'shildi")

# ===== 5. loadBooks ichida chaqirish =====
old = "renderBooks(); if (typeof renderDailyRecommendation === 'function') renderDailyRecommendation();"
new = "renderBooks(); if (typeof renderHeroNfcCard === 'function') renderHeroNfcCard(); if (typeof renderDailyRecommendation === 'function') renderDailyRecommendation();"
if old in c:
    c = c.replace(old, new, 1)
    done.append("loadBooks: chaqiruv qo'shildi")
elif "renderHeroNfcCard()" in c:
    done.append("Chaqiruv allaqachon bor")
else:
    done.append("WARN: loadBooks joyi topilmadi")

F.write_text(c, encoding="utf-8")
print("\n=== NATIJA ===")
for d in done: print("•", d)
