from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")
done = []

# ===== 1. CSS qo'shish =====
if "hero-badge-v2" not in c:
    css = '''
/* Hero yuqori qismi yaxshilash */
.hero-badge-v2 {
  background: linear-gradient(135deg, rgba(22,48,75,0.05), rgba(184,148,68,0.08));
  border: 1px solid rgba(184,148,68,0.3);
  backdrop-filter: blur(8px);
  animation: badgePulse 3s ease-in-out infinite;
}
@keyframes badgePulse {
  0%, 100% { box-shadow: 0 0 0 0 rgba(16,185,129,0.4); }
  50% { box-shadow: 0 0 0 8px rgba(16,185,129,0); }
}
.hero-title-gradient {
  background: linear-gradient(135deg, #16304b 0%, #0f2236 50%, #b89444 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}
.hero-search-v2 {
  background: rgba(255,255,255,0.9);
  backdrop-filter: blur(12px);
  border: 2px solid rgba(184,148,68,0.3);
  box-shadow: 0 8px 32px rgba(22,48,75,0.08);
  transition: all 0.3s ease;
}
.hero-search-v2:focus-within {
  border-color: #b89444;
  box-shadow: 0 12px 40px rgba(184,148,68,0.2);
  transform: translateY(-2px);
}
.hero-search-v2 input::placeholder {
  color: #94a3b8;
  font-style: italic;
}
.hero-desc-highlight {
  position: relative;
  font-weight: 700;
  color: #16304b;
}
.hero-desc-highlight::after {
  content: '';
  position: absolute;
  bottom: -2px;
  left: 0;
  width: 100%;
  height: 3px;
  background: linear-gradient(to right, #b89444, transparent);
  border-radius: 2px;
}
.hero-desc-highlight-gold {
  font-weight: 700;
  color: #96762f;
  text-shadow: 0 1px 2px rgba(184,148,68,0.2);
}
'''
    se = c.find('</style>')
    c = c[:se] + css + c[se:]
    done.append("CSS qo'shildi")

# ===== 2. Badge yangilash =====
old_badge = '<div class="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-white border border-gold/35 shadow-xs text-xs font-bold text-navy">'
new_badge = '<div class="hero-badge-v2 inline-flex items-center gap-2 px-4 py-2 rounded-full text-xs font-bold text-navy">'
if old_badge in c:
    c = c.replace(old_badge, new_badge, 1)
    done.append("Badge yangilandi")

# ===== 3. Sarlavha yangilash =====
old_title = '<h1 class="font-extrabold text-4xl sm:text-5xl lg:text-[52px] tracking-tight leading-[1.12] text-navy">\n<span class="text-navy">Kitob</span><span class="text-gold">Bor</span> ga Xush Kelibsiz\n</h1>'
new_title = '<h1 class="font-extrabold text-4xl sm:text-5xl lg:text-[56px] tracking-tight leading-[1.1]">\n<span class="hero-title-gradient">KitobBor</span> <span class="text-slate-700">ga Xush Kelibsiz</span>\n</h1>'
if old_title in c:
    c = c.replace(old_title, new_title, 1)
    done.append("Sarlavha gradient qilindi")

# ===== 4. Tavsif yangilash =====
old_desc = '<p class="text-base sm:text-lg leading-relaxed text-slate-600 max-w-xl">\nUniversitet kutubxonasidagi minglab ilmiy va badiiy adabiyotlarni real vaqtda qidiring,\n<span class="font-semibold text-navy">2 soatga onlayn bron qiling</span> va NFC karta orqali atigi\n<span class="font-semibold text-gold-dark">3 soniyada</span> olib keting.\n</p>'
new_desc = '<p class="text-base sm:text-lg leading-relaxed text-slate-600 max-w-xl">\nUniversitet kutubxonasidagi minglab ilmiy va badiiy adabiyotlarni real vaqtda qidiring,\n<span class="hero-desc-highlight">2 soatga onlayn bron qiling</span> va NFC karta orqali atigi\n<span class="hero-desc-highlight-gold">3 soniyada</span> olib keting.\n</p>'
if old_desc in c:
    c = c.replace(old_desc, new_desc, 1)
    done.append("Tavsif rangli qilindi")

# ===== 5. Qidiruv yangilash =====
old_search = '<div class="flex items-center bg-white rounded-full border-2 border-gold/55 focus-within:border-gold shadow-soft overflow-hidden transition-all">'
new_search = '<div class="hero-search-v2 flex items-center rounded-full overflow-hidden">'
if old_search in c:
    c = c.replace(old_search, new_search, 1)
    done.append("Qidiruv glassmorphism qilindi")

F.write_text(c, encoding="utf-8")
print("\n=== NATIJA ===")
for d in done: print("•", d)
