from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")
done = []

# ===== 1. CSS =====
if "kb-hero-new" not in c:
    css = '''
/* ===== YANGI HERO DIZAYN ===== */
.kb-hero-new { position: relative; overflow: hidden; background: linear-gradient(135deg, #f8fafc 0%, #eef2f6 100%); }
.kb-hero-new::before {
  content: ''; position: absolute; inset: 0; opacity: 0.04;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='60' height='60' viewBox='0 0 60 60'%3E%3Cpath d='M30 10C25 7 18 7 10 10v40c8-3 15-3 20 0 5-3 12-3 20 0V10c-8-3-15-3-20 0z' fill='none' stroke='%2316304b' stroke-width='1'/%3E%3C/svg%3E");
  background-size: 60px 60px;
}
.kb-hero-content { position: relative; z-index: 2; }
.kb-hero-logo-emblem { width: 280px; height: 280px; margin: 0 auto; }
.kb-floating-book {
  position: absolute; background: white; border-radius: 12px; padding: 12px;
  box-shadow: 0 8px 24px rgba(22,48,75,0.15); border: 1px solid rgba(184,148,68,0.3);
  transition: all 0.3s ease;
}
.kb-floating-book:hover { transform: translateY(-8px) scale(1.05); box-shadow: 0 16px 32px rgba(22,48,75,0.25); }
.kb-floating-book .book-cover { width: 60px; height: 80px; background: linear-gradient(135deg, #16304b, #0f2236); border-radius: 6px; display: flex; align-items: center; justify-content: center; color: #d4b46a; font-size: 10px; font-weight: 700; text-align: center; padding: 4px; }
.kb-floating-book .book-info { margin-top: 8px; }
.kb-floating-book .book-title { font-size: 11px; font-weight: 700; color: #16304b; line-height: 1.2; }
.kb-floating-book .book-meta { font-size: 9px; color: #64748b; margin-top: 2px; }
.kb-floating-book .book-badge { display: inline-block; padding: 2px 6px; background: #b89444; color: white; border-radius: 4px; font-size: 8px; font-weight: 700; margin-top: 4px; }
.kb-search-new { display: flex; align-items: center; background: white; border: 2px solid #e2e8f0; border-radius: 999px; padding: 4px; transition: all 0.3s; }
.kb-search-new:focus-within { border-color: #b89444; box-shadow: 0 4px 12px rgba(184,148,68,0.15); }
.kb-search-new input { flex: 1; padding: 12px 20px; border: none; outline: none; font-size: 15px; color: #16304b; }
.kb-search-new button { padding: 12px 24px; background: #b89444; color: white; border: none; border-radius: 999px; font-weight: 700; cursor: pointer; transition: all 0.3s; }
.kb-search-new button:hover { background: #96762f; }
.kb-cta-group { display: flex; gap: 16px; margin-top: 24px; }
.kb-cta-primary { padding: 14px 32px; background: #16304b; color: white; border-radius: 999px; font-weight: 700; font-size: 15px; transition: all 0.3s; }
.kb-cta-primary:hover { background: #0f2236; transform: translateY(-2px); box-shadow: 0 8px 20px rgba(22,48,75,0.3); }
.kb-cta-secondary { padding: 14px 32px; background: white; color: #16304b; border: 2px solid #16304b; border-radius: 999px; font-weight: 700; font-size: 15px; transition: all 0.3s; }
.kb-cta-secondary:hover { background: #16304b; color: white; }
'''
    se = c.find('</style>')
    c = c[:se] + css + c[se:]
    done.append("CSS qo'shildi")

# ===== 2. Hero'ni almashtirish =====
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
        new_hero = '''<section id="hero-section" class="kb-hero-new py-16 lg:py-24">
<div class="kb-hero-content max-w-[1380px] mx-auto px-4 sm:px-6 lg:px-8">
<div class="grid grid-cols-1 lg:grid-cols-2 gap-12 items-center">
<div class="space-y-6">
<h1 class="font-extrabold text-5xl lg:text-6xl text-navy leading-tight">Welcome to <span class="text-gold">KitobBor</span></h1>
<p class="text-xl text-slate-600 leading-relaxed">Your portal to thousands of books, novels, and educational resources.</p>
<form onsubmit="handleHeroSearchSubmit(event)" class="kb-search-new">
<input type="text" id="hero-search-input" oninput="handleSearchInput(this.value)" placeholder="Search by title, author, or genre..."/>
<button type="submit">
<svg class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="2.4" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M21 21l-4.35-4.35m0 0A7.5 7.5 0 1010.5 18a7.5 7.5 0 006.15-3.35z"/></svg>
</button>
</form>
<div class="kb-cta-group">
<button type="button" onclick="scrollToCatalog()" class="kb-cta-primary">Browse Library</button>
<button type="button" onclick="openLoginModal()" class="kb-cta-secondary">Join for Free</button>
</div>
</div>
<div class="relative flex items-center justify-center">
<div class="kb-hero-logo-emblem">
<img src="assets/logo.png" alt="KitobBor Logo" class="w-full h-full object-contain"/>
</div>
<div class="kb-floating-book" style="top: 10%; left: -10%;">
<div class="book-cover">BOOK</div>
<div class="book-info">
<div class="book-title">Fictional Book D...</div>
<div class="book-meta">★★★★★ · 30 Page</div>
<span class="book-badge">Popular</span>
</div>
</div>
<div class="kb-floating-book" style="top: 5%; right: -5%;">
<div class="book-cover">BOOK</div>
<div class="book-info">
<div class="book-title">Fictional Book D...</div>
<div class="book-meta">★★★★★ · 30 Page</div>
<span class="book-badge">Popular</span>
</div>
</div>
<div class="kb-floating-book" style="bottom: 15%; left: -5%;">
<div class="book-cover">BOOK</div>
<div class="book-info">
<div class="book-title">Fictional Book B...</div>
<div class="book-meta">★★★★★ · 30 Page</div>
<span class="book-badge">Popular</span>
</div>
</div>
<div class="kb-floating-book" style="bottom: 10%; right: -10%;">
<div class="book-cover">BOOK</div>
<div class="book-info">
<div class="book-title">Fictional Book G...</div>
<div class="book-meta">★★★★★ · 50 Page</div>
<span class="book-badge">Popular</span>
</div>
</div>
</div>
</div>
</div>
</section>'''
        c = c[:hs] + new_hero + c[he:]
        done.append("Hero almashtirildi")
else:
    done.append("WARN: hero-section topilmadi")

F.write_text(c, encoding="utf-8")
print("\n=== NATIJA ===")
for d in done: print("•", d)
