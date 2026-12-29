from pathlib import Path

F = Path("frontend/index.html")
c = F.read_text(encoding="utf-8")

# Avval eski Telegram bo'limini olib tashlash (agar noto'g'ri joyda bo'lsa)
import re
old_telegram = re.search(
    r'<div class="bg-white rounded-2xl p-6 shadow-soft border border-slate-200/70">\s*<div class="flex items-center justify-between mb-5">\s*<h3 class="font-bold text-lg text-navy">📱 Telegram ulanish</h3>',
    c
)

if old_telegram:
    # Bu bo'limni to'liq olib tashlash
    start = old_telegram.start()
    # Keyingi </div> ni topish (bo'lim tugashi)
    depth = 0
    end = start
    for i in range(start, len(c)):
        if c[i] == '<' and c[i:i+4] == '<div':
            depth += 1
        elif c[i:i+6] == '</div>':
            if depth == 0:
                end = i + 6
                break
            depth -= 1
    c = c[:start] + c[end:]
    print("[OK] Eski Telegram bo'limi olib tashlandi")

# Yangi Telegram bo'limi — "Parolni o'zgartirish" dan keyin
telegram_section = '''
<div class="bg-white rounded-2xl p-6 shadow-soft border border-slate-200/70">
  <div class="flex items-center justify-between mb-5">
    <h3 class="font-bold text-lg text-navy">📱 Telegram ulanish</h3>
    <button type="button" onclick="bindTelegram()" class="px-4 py-2 rounded-full bg-blue-500 hover:bg-blue-600 text-white text-xs font-bold transition-colors">🔗 Ulash</button>
  </div>
  <div class="flex items-center gap-4">
    <div class="flex-1">
      <label class="block text-xs font-bold uppercase text-navy/80 mb-1">Telegram Chat ID</label>
      <input type="text" id="profile-telegram-chat" placeholder="@userinfobot dan oling" class="w-full px-4 py-2.5 rounded-xl border border-slate-200 focus:border-gold text-sm font-mono outline-none"/>
    </div>
    <div class="text-xs text-slate-500 max-w-xs">
      <p>💡 <b>1-qadam:</b> Telegram'da @userinfobot ga yozing</p>
      <p>💡 <b>2-qadam:</b> ID raqamingizni nusxalang</p>
      <p>💡 <b>3-qadam:</b> "Ulash" tugmasini bosing</p>
    </div>
  </div>
  <div class="mt-3 flex gap-2">
    <button type="button" onclick="testTelegram()" class="px-4 py-2 rounded-full bg-emerald-500 hover:bg-emerald-600 text-white text-xs font-bold transition-colors">📨 Test xabar yuborish</button>
    <span id="telegram-status" class="text-xs text-slate-500 self-center"></span>
  </div>
</div>
'''

# "Parolni o'zgartirish" bo'limining </div> tagidan keyin qo'shish
# "Tasdiqlash" input'dan keyin </div> ni qidiramiz
marker = 'id="profile-confirm-pass"'
if marker in c:
    idx = c.find(marker)
    # Keyingi </div> ni topish (input div tugashi)
    end_input_div = c.find('</div>', idx)
    # Keyingi </div> ni topish (grid div tugashi)
    end_grid_div = c.find('</div>', end_input_div + 6)
    # Keyingi </div> ni topish (asosiy bo'lim tugashi)
    end_section = c.find('</div>', end_grid_div + 6)
    
    if end_section != -1:
        c = c[:end_section] + telegram_section + c[end_section:]
        print("[OK] Telegram bo'limi 'Parolni o'zgartirish' dan keyin qo'shildi")
    else:
        print("[WARN] Parol bo'limi tugashi topilmadi")
else:
    print("[WARN] profile-confirm-pass topilmadi")

F.write_text(c, encoding="utf-8")
print("✅ Telegram bo'limi to'g'ri joyga qo'shildi")
