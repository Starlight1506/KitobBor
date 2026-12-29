from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")

# O'rtadagi SVG logoni topish (211-222 qatorlar)
# Boshlanish: <svg class="w-[250px] h-[250px] sm:w-[305px] sm:h-[305px] drop-shadow-sm" viewBox="0 0 320 320" fill="none">
# Tugash: </svg> (to'g'ridan-to'g'ri matn tagida)

start_marker = '<svg class="w-[250px] h-[250px] sm:w-[305px] sm:h-[305px] drop-shadow-sm" viewBox="0 0 320 320" fill="none">'
start_idx = c.find(start_marker)

if start_idx == -1:
    print("❌ O'rtadagi SVG logo topilmadi")
else:
    # Balanced SVG topish (ichida boshqa <svg> bo'lishi mumkin)
    i = start_idx
    depth = 0
    end_idx = None
    while i < len(c):
        if c.startswith('<svg', i):
            depth += 1; i += 4
        elif c.startswith('</svg>', i):
            depth -= 1
            if depth == 0:
                end_idx = i + 6; break
            i += 6
        else:
            i += 1
    
    if end_idx:
        # Yangi logo (rasm + chiroyli fon/soya)
        new_logo = '''<img src="assets/logo.jpg" alt="KitobBor Logo" class="w-[250px] h-[250px] sm:w-[305px] sm:h-[305px] object-contain drop-shadow-lg rounded-full bg-white/50 p-2"/>'''
        
        c = c[:start_idx] + new_logo + c[end_idx:]
        F.write_text(c, encoding="utf-8")
        print("✅ O'rtadagi logo almashtirildi (SVG → logo.jpg)")
    else:
        print("❌ SVG tugashi topilmadi")
