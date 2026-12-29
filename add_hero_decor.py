from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")
done = []

# 1. Opacityni biroz oshiramiz (belgilar ko'rinsin)
if 'opacity-[0.09]' in c and 'hero-deco-v2' not in c:
    c = c.replace('opacity-[0.09]', 'opacity-[0.14]', 1)
    done.append("Fon opacity 0.09 → 0.14")

# 2. Mavjud blok oxiriga yangi dekoratsiyalar qo'shish
marker = 'class="absolute left-10 bottom-6 w-20 h-20 text-gold rotate-12"'
if marker in c and 'hero-deco-v2' not in c:
    idx = c.find(marker)
    end_svg = c.find('</svg>', idx) + len('</svg>')
    deco = '''<!-- hero-deco-v2 -->
<svg class="absolute right-[6%] top-[18%] w-14 h-14 text-navy rotate-6" fill="none" stroke="currentColor" stroke-width="1.6" viewBox="0 0 48 48"><path d="M44 6L6 22l14 5 3 15 8-11 13 8z"/><path d="M20 27l24-21"/></svg>
<svg class="absolute right-[3%] bottom-[10%] w-24 h-24 text-navy" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 64 64"><circle cx="32" cy="32" r="26"/><polygon points="32,10 37,32 32,54 27,32"/><polygon points="10,32 32,27 54,32 32,37"/></svg>
<svg class="absolute left-[18%] top-[8%] w-8 h-8 text-gold" fill="none" stroke="currentColor" stroke-width="1.6" viewBox="0 0 32 32"><path d="M16 3l3 10 10 3-10 3-3 10-3-10-10-3 10-3z"/></svg>
<svg class="absolute left-[6%] top-[42%] w-6 h-6 text-gold" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path d="M12 5v14M5 12h14"/></svg>
<svg class="absolute right-[30%] top-[4%] w-5 h-5 text-navy" fill="none" stroke="currentColor" stroke-width="1.8" viewBox="0 0 24 24"><path d="M12 3l2.2 6.8H21l-5.5 4 2.1 6.8L12 16.6l-5.6 4 2.1-6.8-5.5-4h6.8z"/></svg>
<svg class="absolute left-[40%] bottom-[4%] w-6 h-6 text-gold" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path d="M12 5v14M5 12h14"/></svg>
<svg class="absolute right-[14%] top-[6%] w-12 h-12 text-gold -rotate-6" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 64 64"><path d="M32 18C25 14 16 14 8 17v28c8-3 17-3 24 1 7-4 16-4 24-1V17c-8-3-17-3-24 1z"/><path d="M32 18v28"/></svg>
<svg class="absolute left-[3%] bottom-[30%] w-10 h-10 text-navy rotate-3" fill="none" stroke="currentColor" stroke-width="1.6" viewBox="0 0 48 48"><path d="M10 8h24a4 4 0 014 4v28H14a4 4 0 01-4-4z"/><path d="M14 36h24"/></svg>
<circle class="absolute left-[50%] top-[12%] w-2 h-2 text-navy" fill="currentColor" cx="4" cy="4" r="3"/>
<circle class="absolute right-[8%] bottom-[40%] w-2 h-2 text-gold" fill="currentColor" cx="4" cy="4" r="3"/>
'''
    c = c[:end_svg] + deco + c[end_svg:]
    done.append("8 ta yangi dekor belgisi qo'shildi")
elif 'hero-deco-v2' in c:
    done.append("Dekoratsiyalar allaqachon bor")
else:
    done.append("WARN: marker topilmadi")

F.write_text(c, encoding="utf-8")
print("\n=== NATIJA ===")
for d in done: print("•", d)
