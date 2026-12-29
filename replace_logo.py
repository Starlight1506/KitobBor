from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")

# Eski logo bloki (110-115 qatorlar)
old_logo = '''<button type="button" onclick="switchView('home')" class="flex items-center gap-2.5 group shrink-0 text-left">
<div class="w-10 h-10 rounded-full bg-navy/5 border border-gold/40 flex items-center justify-center group-hover:scale-105 transition-transform">
<svg class="w-8 h-8" viewBox="0 0 44 44" fill="none"><circle cx="22" cy="22" r="20" stroke="#16304b" stroke-width="1.8"/><circle cx="22" cy="22" r="17" stroke="#b89444" stroke-width="1.2" stroke-dasharray="3 2"/><path d="M22 14.5C19 12.6 14.8 12.4 11 13.8V28.6C14.8 27.2 19 27.5 22 29.5C25 27.5 29.2 27.2 33 28.6V13.8C29.2 12.4 25 12.6 22 14.5Z" fill="#fff" stroke="#16304b" stroke-width="1.9" stroke-linejoin="round"/><path d="M22 14.5V29.5" stroke="#b89444" stroke-width="1.8"/><path d="M14 17.5H19M14 21H19M25 17.5H30M25 21H30" stroke="#b89444" stroke-width="1.4" stroke-linecap="round"/></svg>
</div>
<span class="font-extrabold text-[22px] tracking-tight leading-none"><span class="text-navy">Kitob</span><span class="text-gold">Bor</span></span>
</button>'''

# Yangi logo (faqat rasm, matn yo'q)
new_logo = '''<button type="button" onclick="switchView('home')" class="flex items-center gap-2.5 group shrink-0 text-left">
<img src="assets/logo.jpg" alt="KitobBor Logo" class="h-10 w-10 rounded-full object-cover group-hover:scale-105 transition-transform"/>
</button>'''

if old_logo in c:
    c = c.replace(old_logo, new_logo, 1)
    F.write_text(c, encoding="utf-8")
    print("✅ Logo almashtirildi (SVG → logo.jpg, matn olib tashlandi)")
else:
    print("❌ Eski logo bloki topilmadi")
